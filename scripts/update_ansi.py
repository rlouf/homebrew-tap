"""Pin the Apple Silicon formula to the latest stable rlouf/ansi release."""

import json
from pathlib import Path
import re
import subprocess

REPO = "rlouf/ansi"
FORMULA = Path("Formula/ansi.rb")
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"
SHA256 = r"[0-9a-f]{64}"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def updated_formula(formula, release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch("v" + VERSION, tag):
        return formula

    version = tag[1:]
    current = re.search(rf"/download/v({VERSION})/", formula)[1]
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        return formula

    archive = f"ansi-{version}-aarch64-apple-darwin.tar.gz"
    assets = {asset["name"]: asset for asset in release["assets"]}
    digest = assets[archive]["digest"]
    if not digest or not re.fullmatch(f"sha256:{SHA256}", digest):
        raise ValueError(f"Missing SHA-256 digest for {archive}")
    sha = digest.split(":")[1]
    if version == current:
        if f'  sha256 "{sha}"' not in formula:
            raise ValueError(f"{tag} has changed since publication. Review it manually.")
        return formula

    checksum = gh("release", "download", tag, "--repo", REPO,
                  "--pattern", archive + ".sha256", "--output", "-")
    if checksum.split() != [sha, archive]:
        raise ValueError(f"Published checksum does not match GitHub's digest for {archive}")

    url = f"https://github.com/{REPO}/releases/download/{tag}/{archive}"
    updated, count = re.subn(
        rf'^  url "[^"]+"\n  sha256 "{SHA256}"$',
        f'  url "{url}"\n  sha256 "{sha}"', formula, flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError("Expected one URL and checksum in the formula")
    return updated


if __name__ == "__main__":
    release = json.loads(gh("api", f"repos/{REPO}/releases/latest"))
    original = FORMULA.read_text()
    updated = updated_formula(original, release)
    if updated != original:
        FORMULA.write_text(updated)
        print(release["tag_name"])
