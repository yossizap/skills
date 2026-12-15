# Sources and adaptation

Original workflow written for this collection. It draws on [Perfetto CPU scheduling documentation](https://perfetto.dev/docs/data-sources/cpu-scheduling), [Perfetto's scheduling blockage case study](https://perfetto.dev/docs/case-studies/scheduling-blockages), and the [PerfettoSQL table reference](https://perfetto.dev/docs/analysis/sql-tables). Google's [Perfetto agent skill design](https://github.com/google/perfetto/blob/main/ai/skills/README.md) informed the symptom-based routing and separation of measured facts from hypotheses. No upstream skill text or code is copied. The procedure is scoped to ordinary native engineering workloads and does not assume Android, Perfetto, or a specific profiler is installed.

For conflicting memory accesses see [Clang ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html).
