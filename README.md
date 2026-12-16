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

## Install Coworker

[ansi-coworker](https://github.com/rlouf/ansi-coworker) runs a Linear and
GitHub agent. The formula installs vfkit and a private copy of Python,
ansi, the runtime and the guest helper. It exposes one command.

```sh
brew install rlouf/tap/ansi-coworker
ansi-coworker
```

The fully qualified name works on a fresh Homebrew installation.
Use `brew install ansi-coworker` only if you already have this tap and
Homebrew trusts the formula. Running `ansi-coworker` opens setup or your
existing dashboard. You can install, upgrade and remove Coworker
independently of the public `ansi` command.

Let active work finish and stop the services before an upgrade.

```sh
ansi-coworker stop
brew update
brew upgrade rlouf/tap/ansi-coworker
ansi-coworker start
```

Stopping a temporary Cloudflare tunnel expires the URL. In that case run
`ansi-coworker` to renew it and update both Linear URLs and any GitHub webhook.
See [setup and upgrades](https://github.com/rlouf/ansi-coworker/blob/main/docs/setup.md#switch-launchers-or-upgrade).

## Updating a formula

The [ansi](https://github.com/rlouf/ansi/actions/workflows/release.yml) and
[Coworker](https://github.com/rlouf/ansi-coworker/actions/workflows/release.yml)
release workflows can dispatch [Update formula](https://github.com/rlouf/homebrew-tap/actions/workflows/update.yml)
on `main`. The default input is `ansi`. For Coworker, pass `formula=ansi-coworker`.
Each repository needs its own `TAP_REPOSITORY_TOKEN` secret with Actions write
access to this tap. Only the tap's publishing job writes formula commits.

To retry without rebuilding the published assets, run one of these commands.

```sh
gh workflow run update.yml --repo rlouf/homebrew-tap --ref main -f formula=ansi
gh workflow run update.yml --repo rlouf/homebrew-tap --ref main -f formula=ansi-coworker
```

The tap checks the latest stable Apple Silicon archive’s published checksum
against GitHub’s SHA-256 digest. Homebrew verifies the download and tests
the upgrade on an Apple Silicon runner. The workflow commits the tested
formula when the release is newer. If an existing release changes in place,
the workflow stops for manual review.

## Testing on a Mac

Run `brew test rlouf/tap/ansi` to check the installed binaries and `ansi doctor`.
CI also runs `python3 tests/session.py` with a local model. On hosted runners
without nested virtualization, that turn skips VM boot. To check the guest on
an Apple Silicon Mac, start `ansi` in a scratch directory with a configured model
and ask it to run `uname -s` in its shell. The guest should report `Linux`.

## Install Assistant

[ansi-assistant](https://github.com/rlouf/ansi-assistant) manages local
Markdown agents, chat and routines on Apple Silicon macOS or Linux
(x86-64 and ARM64). It includes a private Python and ansi runtime.

```sh
brew install rlouf/tap/ansi-assistant
ansi-assistant --version
ansi-assistant setup
```

Run setup from your project directory. Homebrew installs vfkit on macOS.
Linux needs KVM and QEMU. On ARM64 Ubuntu also install ipxe-qemu.
Use `ansi-assistant doctor` to check prerequisites. For upgrades, stop
the live service or run `ansi-assistant disable-service` for a managed unit,
then upgrade and rerun setup with the same project.
