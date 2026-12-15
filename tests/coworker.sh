#!/bin/bash
set -euo pipefail

tap="$(brew --repository rlouf/tap)"
formula="$tap/Formula/ansi-coworker.rb"
candidate="$PWD/Formula/ansi-coworker.rb"
fixture="$PWD/tests/coworker_profile.py"
if [[ ! -e "$formula" ]] || cmp -s "$formula" "$candidate"; then
    # The first release has no previous archive. Install the same verified
    # bits in a different keg so cleanup still exercises relocation.
    awk '{print} /^  url / {print "  version \"0.0.1\""}' "$candidate" > "$formula"
fi

# Short names require trust even when the tap is already present.
# Limit trust on this disposable runner to the formula under test.
brew trust --formula rlouf/tap/ansi-coworker
brew install ansi-coworker
old=$(cd "$(brew --prefix ansi-coworker)" && pwd -P)
profile=$(mktemp -d /private/tmp/coworker-test.XXXXXXXX)
trap 'rm -rf "$profile"' EXIT
cd "$profile"
python3 "$fixture" seed
cp "$candidate" "$formula"
brew upgrade ansi-coworker
brew cleanup ansi-coworker
test ! -d "$old"
brew test rlouf/tap/ansi-coworker
command -v ansi-coworker
test ! -e "$(brew --prefix)/bin/ansi"
test ! -e "$(brew --prefix)/bin/ansi-coworker-github-policy"
python3 "$fixture" check
brew uninstall --force ansi-coworker
test ! -e "$(brew --prefix)/bin/ansi-coworker"
test -f "$profile/.local/state/ansi-coworker/receiver.env"
