# Source and adaptations

- Original design for this collection, informed by [llm-d/llm-d-pd-utils networking tests](https://github.com/llm-d/llm-d-pd-utils) (accessed 2026-12-14). Its topology and inter-pod throughput checks motivated a narrower workflow for a known application's stream. Kubernetes discovery, GPU topology, RDMA, and deployment automation were not imported.
- [iperf3 manual](https://software.es.net/iperf/invoking.html) supports bounded TCP/UDP measurements, JSON output, direction, and stream-count controls.
- [RFC 6349, Framework for TCP Throughput Testing](https://www.rfc-editor.org/info/rfc6349/) informs the TCP equilibrium, RTT, and bandwidth-delay-product interpretation. Its managed-service assumptions are not applied universally.

No upstream text or code is copied. The pinyin cue, application stream framing, measurement boundaries, and reporting procedure are original to this collection. Upstream authors do not endorse this skill.
