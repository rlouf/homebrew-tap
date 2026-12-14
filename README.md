# Homebrew tap

Install [ansi](https://github.com/rlouf/ansi) on an Apple Silicon Mac with
[Homebrew](https://brew.sh/).

```sh
brew install rlouf/tap/ansi
ansi --version
```

Homebrew installs `vfkit` and shell completions for Bash, Zsh and Fish.
Run `ansi init` to configure a model, then `ansi doctor` to check your setup.
Start `ansi` in your project. The first session downloads the Linux VM boot files.

To upgrade, finish any active work and restart the runtime after updating.

```sh
brew update
brew upgrade rlouf/tap/ansi
ansi runtime restart
```

To remove all installed versions, run `ansi runtime stop` followed by
`brew uninstall --force rlouf/tap/ansi`. This keeps your ansi configuration and sessions.

See the [quickstart](https://rlouf.github.io/ansi/reference/#quickstart) for
other platforms and your first session.

## Updating the formula

After publishing a stable release, the
[ansi release workflow](https://github.com/rlouf/ansi/actions/workflows/release.yml)
starts [Update ansi](https://github.com/rlouf/homebrew-tap/actions/workflows/update.yml)
on `main`. The tap reads the [latest stable release](https://github.com/rlouf/ansi/releases/latest)
and checks the Apple Silicon archive’s published checksum against GitHub’s
SHA-256 digest. Homebrew verifies the download and tests the upgrade on an
Apple Silicon runner. Only the publishing job can write to the tap. It
commits the tested formula when the release is newer.

If a trigger is missed or an update fails, run **Update ansi** manually
on `main` to retry with the existing release assets.

If a release is replaced in place, the workflow stops for manual review.
Prefer a new version so that `brew upgrade` picks up the change.

## Testing on a Mac

Run `brew test rlouf/tap/ansi` to check the installed binaries and `ansi doctor`.
CI also runs `python3 tests/session.py` with a local model. On hosted runners
without nested virtualization, that turn skips VM boot. To check the guest on
an Apple Silicon Mac, start `ansi` in a scratch directory with a configured model
and ask it to run `uname -s` in its shell. The guest should report `Linux`.
