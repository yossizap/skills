# Local server lifecycle for browser checks

Use the project's existing test server when available. The helper is useful when a bounded standalone check needs one or more owned local servers:

```sh
python3 scripts/with_server.py --server 'npm run dev' --port 5173 --timeout 30 \
  --command-timeout 120 -- python3 /path/to/browser-check.py
```

Pair repeated --server and --port arguments, select free local ports, and pass a retained --log-dir if the task needs specific artifact paths. The helper rejects a pre-existing listener so readiness does not silently identify another service. A TCP connection establishes only listening, not route/database/application health; the test command checks the meaningful page/API state.

Server output goes to files so a verbose child cannot fill an unread pipe. POSIX process groups let cleanup terminate shell children as well as the launcher. The bounded test command has its own owned group. Only these groups are cleaned up; no global process-name kill is used. On Windows use the maintained native runner until equivalent process-tree ownership is implemented.

The wrapper propagates the test exit status and reports startup/timeout failures. It does not turn an empty test or a screenshot alone into a functional pass. No Node/browser package download is performed by this helper.
