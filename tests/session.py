"""Run one turn through the installed frontend and runtime without API credentials."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import subprocess
import tempfile
from threading import Thread


class Model(BaseHTTPRequestHandler):
    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert request["model"] == "test"
        reply = b'data: {"id":"1","choices":[{"index":0,"delta":{"role":"assistant","content":"ready"},"finish_reason":"stop"}]}\n\ndata: [DONE]\n\n'
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(reply)))
        self.end_headers()
        self.wfile.write(reply)


with tempfile.TemporaryDirectory() as home, HTTPServer(("127.0.0.1", 0), Model) as model:
    Thread(target=model.serve_forever, daemon=True).start()
    project = Path(home) / "project"
    project.mkdir()
    (project / "ansi.toml").write_text(
        '[[models]]\nname = "local"\nmodel = "test"\ndefault = true\n'
        f'url = "http://127.0.0.1:{model.server_port}/v1/chat/completions"\n'
    )
    env = {"HOME": home, "PATH": os.environ["PATH"]}
    # Hosted macOS runners lack nested virtualization. This turn requests no tools.
    if os.environ.get("ANSI_SHELL_CONTROLLER"):
        env["ANSI_SHELL_CONTROLLER"] = os.environ["ANSI_SHELL_CONTROLLER"]
    try:
        reply = subprocess.check_output(
            ["ansi", "Reply with ready."], cwd=project, env=env, text=True, timeout=120
        )
        assert reply.strip() == "ready", reply
    finally:
        subprocess.run(["ansi", "runtime", "stop"], cwd=project, env=env, timeout=20)
        model.shutdown()
