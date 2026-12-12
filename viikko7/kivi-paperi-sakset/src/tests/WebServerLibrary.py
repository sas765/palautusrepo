"""Robot Framework keywords for managing the game web server."""

import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


class WebServerLibrary:
    """Starts and stops a local game server for browser tests."""

    def __init__(self):
        self.project_dir = Path(__file__).resolve().parents[2]
        self.process = None
        self.url = "http://127.0.0.1:8765"

    def start_web_server(self):
        """Start the web app and wait until it serves requests."""
        self.process = subprocess.Popen(
            [
                sys.executable,
                "src/index.py",
                "--host",
                "127.0.0.1",
                "--port",
                "8765",
            ],
            cwd=self.project_dir,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        for _ in range(50):
            if self.process.poll() is not None:
                raise RuntimeError("Web-palvelin sulkeutui käynnistyksen yhteydessä.")
            try:
                urllib.request.urlopen(self.url, timeout=1)
                return
            except (urllib.error.URLError, TimeoutError):
                time.sleep(0.1)

        self.stop_web_server()
        raise RuntimeError("Web-palvelin ei käynnistynyt määräajassa.")

    def stop_web_server(self):
        """Stop the web app process."""
        if self.process and self.process.poll() is None:
            self.process.terminate()
            self.process.wait(timeout=5)
        self.process = None

    def run_cli_game(self, *inputs):
        """Run a scripted command-line game and return its output."""
        result = subprocess.run(
            [sys.executable, "src/index.py", "--cli"],
            input="\n".join(inputs) + "\n",
            cwd=self.project_dir,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )
        return result.stdout
