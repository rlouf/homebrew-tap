from unittest import TestCase
from unittest.mock import patch

from scripts.update_ansi import updated_formula


class UpdateAnsi(TestCase):
    def setUp(self):
        self.old = (
            '  url "https://github.com/rlouf/ansi/releases/download/v0.9.0/'
            'ansi-0.9.0-aarch64-apple-darwin.tar.gz"\n'
            f'  sha256 "{"a" * 64}"\n'
        )
        self.sha = "b" * 64
        self.archive = "ansi-0.10.0-aarch64-apple-darwin.tar.gz"
        self.release = {
            "tag_name": "v0.10.0", "prerelease": False, "draft": False,
            "assets": [{"name": self.archive, "digest": "sha256:" + self.sha}],
        }

    @patch("scripts.update_ansi.gh")
    def test_update_once(self, gh):
        gh.return_value = f"{self.sha}  {self.archive}\n"
        new = updated_formula(self.old, self.release)
        self.assertEqual(new, self.old.replace("0.9.0", "0.10.0").replace("a" * 64, self.sha))
        self.assertEqual(updated_formula(new, self.release), new)
        gh.assert_called_once()

    @patch("scripts.update_ansi.gh")
    def test_invalid_checksums(self, gh):
        for checksum in [f"{'f' * 64}  {self.archive}", f"{self.sha}  wrong.tar.gz", ""]:
            with self.subTest(checksum=checksum), self.assertRaises(ValueError):
                gh.return_value = checksum
                updated_formula(self.old, self.release)

    def test_no_downgrades_or_unstable_releases(self):
        for change in ({"tag_name": "v0.8.0"}, {"tag_name": "v1.0.0-rc.1"},
                       {"draft": True}, {"prerelease": True}):
            with self.subTest(change=change):
                self.assertEqual(updated_formula(self.old, {**self.release, **change}), self.old)

    def test_replaced_release_needs_review(self):
        with self.assertRaisesRegex(ValueError, "changed since publication"):
            updated_formula(self.old.replace("0.9.0", "0.10.0"), self.release)

    @patch("scripts.update_ansi.gh")
    def test_coworker_uses_its_own_archive_and_repository(self, gh):
        old = self.old.replace("rlouf/ansi/", "rlouf/ansi-coworker/").replace(
            "/ansi-0.", "/ansi-coworker-0."
        )
        with self.assertRaises(KeyError):
            updated_formula(old, self.release, "ansi-coworker")
        archive = self.archive.replace("ansi-", "ansi-coworker-")
        self.release["assets"][0]["name"] = archive
        gh.return_value = f"{self.sha}  {archive}\n"
        new = updated_formula(old, self.release, "ansi-coworker")
        self.assertIn(f"rlouf/ansi-coworker/releases/download/v0.10.0/{archive}", new)
        self.assertEqual(updated_formula(new, self.release, "ansi-coworker"), new)
        gh.assert_called_once_with("release", "download", "v0.10.0", "--repo",
                                   "rlouf/ansi-coworker", "--pattern",
                                   archive + ".sha256", "--output", "-")
