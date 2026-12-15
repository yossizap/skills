# CPU and pipeline profiler selection

Use Tracy for instrumented stage timelines, queue waits, sampled depths and asynchronous CPU/GPU relationships. Use the owning project's capture and instrumentation configuration. Retain its source revision, .tracy capture and exported statistics. Compare the final release workload without instrumentation.

Use Linux perf for sampled on-CPU execution and real hardware counters. Start with the same representative release workload and its debug symbols. Check available events with perf list. A basic aggregate run is perf stat -- ./program args. For a call profile use perf record -g -- ./program args and perf report; choose frame-pointer or DWARF unwinding according to how the binary was built. Record event availability, sampling period and any lost samples or multiplexing. Use perf annotate on the selected hotspot to relate instructions to samples. An on-CPU profile can miss time waiting for another stage; use a timeline or the appropriate scheduler events for that question.

Use Valgrind Callgrind for instruction costs attributed across caller/callee paths. Run valgrind --tool=callgrind --callgrind-out-file=callgrind.out.%p ./program args. Inspect the matching output with callgrind_annotate --inclusive=yes --tree=both or open it with KCachegrind. Compare self and inclusive costs before selecting a leaf.

Use Cachegrind for reproducible instruction counts and per-line attribution. Run valgrind --tool=cachegrind ./program args, then cg_annotate on the retained output. Cache and branch simulation depend on version and options. Simulated misses have limited correspondence to modern hardware; use supported perf hardware events to investigate actual cache behavior. Valgrind execution overhead prevents its elapsed runtime from establishing production latency. Verify instruction and platform support before choosing it for vector-heavy Arm or x86 code.

KCachegrind is a report viewer. Keep the report, source revision, debug symbols, workload and collection command together so it can be reopened offline.

Primary manuals
- https://valgrind.org/docs/manual/cl-manual.html
- https://valgrind.org/docs/manual/cg-manual.html
- https://perfwiki.github.io/
- Installed perf stat, perf record, perf report and perf annotate manual pages
