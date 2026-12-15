# Codec benchmark interpretation

Match target, software, workload, power/clock/thermal state, surfaces and requested quality controls. Count completed useful frames over a declared interval; queues or asynchronous submissions are not completed throughput. Warm-up and repeated runs should address the workload's transient and thermal behavior.

Separate encode/decode kernel or engine intervals from host preparation, I/O and transfer cost. End-to-end capacity includes the actual bottleneck and errors/drops. Compare output correctness before speed. A planner estimate from vendor documentation is not a measured local result.

PSNR/SSIM needs a reference, frame alignment and declared pixel/color treatment. Rate-control/bitrate differences can trade quality for speed. Report both dimensions when requested and avoid treating a speed-only fixture as an acceptance test for arbitrary media.
