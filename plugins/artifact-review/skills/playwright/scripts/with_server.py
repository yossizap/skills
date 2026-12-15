#!/usr/bin/env python3
"""Run a bounded local browser/test command with owned POSIX server groups and file logs."""
import argparse
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import time

def listening(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.2):
            return True
    except OSError:
        return False

def stop_group(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    deadline = time.monotonic() + 2
    while time.monotonic() < deadline:
        process.poll()
        try:
            os.killpg(process.pid, 0)
        except ProcessLookupError:
            break
        time.sleep(0.05)
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    process.wait()

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", action="append", required=True)
    parser.add_argument("--port", type=int, action="append", required=True)
    parser.add_argument("--timeout", type=float, default=30)
    parser.add_argument("--command-timeout", type=float, default=120)
    parser.add_argument("--log-dir")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if os.name != "posix":
        parser.error("this helper owns POSIX process groups; use the project's native Windows runner")
    if len(args.server) != len(args.port) or not command:
        parser.error("pair every --server with --port and provide a command after --")
    if len(set(args.port)) != len(args.port) or any(p < 1 or p > 65535 for p in args.port):
        parser.error("ports must be distinct values in 1..65535")
    if args.timeout <= 0 or args.command_timeout <= 0:
        parser.error("timeouts must be positive")
    if any(listening(port) for port in args.port):
        parser.error("a requested port is already listening; select an owned free port")
    logs = Path(args.log_dir) if args.log_dir else Path(tempfile.mkdtemp(prefix="skill-servers-"))
    logs.mkdir(parents=True, exist_ok=True)
    print("Server logs: " + str(logs.resolve()), flush=True)
    children, handles = [], []
    def interrupted(signum, frame):
        raise SystemExit(128 + signum)
    old_handlers = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGTERM, signal.SIGINT)}
    try:
        for i, (server, port) in enumerate(zip(args.server, args.port)):
            handle = (logs / ("server-%d.log" % i)).open("wb")
            handles.append(handle)
            process = subprocess.Popen(server, shell=True, start_new_session=True,
                                       stdout=handle, stderr=subprocess.STDOUT)
            children.append(process)
            deadline = time.monotonic() + args.timeout
            while True:
                if process.poll() is not None:
                    raise RuntimeError("server exited before readiness; inspect log %d" % i)
                if listening(port):
                    break
                if time.monotonic() >= deadline:
                    raise RuntimeError("server readiness timed out; inspect log %d" % i)
                time.sleep(0.05)
        # The command can spawn children too; give it the same owned-group cleanup.
        process = subprocess.Popen(command, start_new_session=True)
        children.append(process)
        try:
            return process.wait(timeout=args.command_timeout)
        except subprocess.TimeoutExpired:
            print("Test command timed out", file=sys.stderr)
            return 124
    finally:
        for process in reversed(children):
            stop_group(process)
        for handle in handles:
            handle.close()
        for sig, handler in old_handlers.items():
            signal.signal(sig, handler)

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        sys.exit(1)
