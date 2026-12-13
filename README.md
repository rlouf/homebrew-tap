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

To remove the commands, run `ansi runtime stop` followed by
`brew uninstall rlouf/tap/ansi`. This keeps your ansi configuration and sessions.

See the [quickstart](https://rlouf.github.io/ansi/reference/#quickstart) for
other platforms and your first session.
