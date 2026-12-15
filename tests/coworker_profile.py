"""Reopen the same disposable dashboard on both sides of a Homebrew upgrade."""

import os
import pty
import subprocess
import sys
from pathlib import Path

home = Path.cwd().resolve()
state = home / ".local/state/ansi-coworker"
settings = state / "receiver.env"

if sys.argv[1] == "seed":
    os.umask(0o077)
    state.mkdir(parents=True)
    settings.write_text(
        "LINEAR_CLIENT_ID=fixture\n"
        "LINEAR_CLIENT_SECRET=local-client\n"
        "LINEAR_WEBHOOK_SECRET=local-signing\n"
        "LINEAR_REDIRECT_URI=https://ansi.example.org/oauth/callback\n"
        "LINEAR_TEAM_ID=fixture-team\nLINEAR_ACTOR_IDS=fixture-user\n"
    )
    (home / "saved").write_bytes(settings.read_bytes())

env = {"HOME": str(home), "PATH": os.environ["PATH"], "TERM": "dumb"}
master, slave = pty.openpty()
try:
    with subprocess.Popen(["ansi-coworker"], stdin=slave, stdout=slave,
                          stderr=slave, env=env) as process:
        os.write(master, b"\n")
        try:
            assert process.wait(timeout=20) == 0
        except subprocess.TimeoutExpired:
            process.kill()
            raise
        output = os.read(master, 8192)
        assert b"Your installation" in output and b"ansi.example.org" in output
        assert b"local-client" not in output and b"local-signing" not in output
finally:
    os.close(slave)
    os.close(master)
assert settings.read_bytes() == (home / "saved").read_bytes()
assert settings.stat().st_mode & 0o777 == 0o600
