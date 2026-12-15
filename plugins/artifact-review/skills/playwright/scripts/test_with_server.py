"""Regression checks for bounded startup, verbose output and owned-child cleanup."""
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import unittest

HELPER = Path(__file__).with_name('with_server.py')

def free_port():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        return sock.getsockname()[1]

def running(pid):
    try:
        state = Path('/proc/%d/stat' % pid).read_text().split(') ', 1)[1].split()[0]
        return state != 'Z'
    except FileNotFoundError:
        return False

@unittest.skipUnless(os.name == 'posix' and Path('/proc').exists(), 'POSIX process checks')
class ServerLifecycle(unittest.TestCase):
    def exercise(self, child_exit):
        with tempfile.TemporaryDirectory(prefix='server-helper-test-') as tmp:
            root = Path(tmp)
            port = free_port()
            script = root/'server.py'
            pidfile = root/'pid'
            script.write_text('''import os, sys\nfrom pathlib import Path\nfrom http.server import HTTPServer, BaseHTTPRequestHandler\nPath(sys.argv[2]).write_text(str(os.getpid()))\nsys.stdout.write('x' * 524288); sys.stdout.flush()\nclass Handler(BaseHTTPRequestHandler):\n def do_GET(self):\n  self.send_response(200); self.end_headers(); self.wfile.write(b'fixture-ready')\nHTTPServer(('127.0.0.1', int(sys.argv[1])), Handler).serve_forever()\n''')
            import shlex
            server = ' '.join(shlex.quote(x) for x in [sys.executable, str(script), str(port), str(pidfile)])
            check = "import urllib.request; assert urllib.request.urlopen('http://127.0.0.1:%d').read()==b'fixture-ready'; raise SystemExit(%d)" % (port, child_exit)
            result = subprocess.run([sys.executable,str(HELPER),'--server',server,'--port',str(port),
                '--timeout','5','--command-timeout','5','--log-dir',str(root/'logs'),'--',sys.executable,'-c',check],
                capture_output=True,text=True,timeout=15)
            self.assertEqual(result.returncode, child_exit, result.stdout+result.stderr)
            self.assertGreaterEqual((root/'logs/server-0.log').stat().st_size, 524288)
            self.assertFalse(running(int(pidfile.read_text())), 'owned server child survived cleanup')

    def test_noisy_server_and_cleanup(self):
        self.exercise(0)

    def test_command_failure_propagates_and_cleans_up(self):
        self.exercise(7)

    def test_occupied_port_is_rejected_without_stopping_owner(self):
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0));sock.listen()
            result = subprocess.run([sys.executable,str(HELPER),'--server','exit 99','--port',str(sock.getsockname()[1]),'--',sys.executable,'-c','pass'],capture_output=True,text=True,timeout=5)
            self.assertEqual(result.returncode,2)
            self.assertIn('already listening',result.stderr)
            self.assertGreater(sock.fileno(),-1)

    def test_startup_failure_is_not_readiness(self):
        result = subprocess.run([sys.executable,str(HELPER),'--server','exit 9','--port',str(free_port()),'--timeout','1','--',sys.executable,'-c','pass'],capture_output=True,text=True,timeout=5)
        self.assertEqual(result.returncode,1)
        self.assertIn('before readiness',result.stderr)

if __name__=='__main__':
    unittest.main()
