"""Convert Mermaid with staged draw.io scripts and an installed Chromium browser."""
import functools
import http.server
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading

base = Path(__file__).resolve().parents[1]
bundle_dir = Path(os.environ.get("DRAWIO_BUNDLE_DIR", str(base / "assets/converter-bundles")))
if not (bundle_dir / "viewer-static.min.js").is_file():
    sys.exit("Offline converter assets are not staged. Set DRAWIO_BUNDLE_DIR to an existing cache, use draw.io Desktop, or use mermaid-to-drawio.js with its publisher-hosted converter.")
handler = functools.partial(
    http.server.SimpleHTTPRequestHandler,
    directory=str(bundle_dir),
)
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
env = dict(os.environ, DRAWIO_BUNDLE_BASE=f"http://127.0.0.1:{server.server_port}/")
try:
    with subprocess.Popen(
        ["node", str(base / "scripts/mermaid-to-drawio.js"), *sys.argv[1:]],
        env=env,
        start_new_session=True,
    ) as process:
        try:
            code = process.wait(timeout=120)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            raise
finally:
    server.shutdown()
    server.server_close()
    thread.join()
sys.exit(code)
