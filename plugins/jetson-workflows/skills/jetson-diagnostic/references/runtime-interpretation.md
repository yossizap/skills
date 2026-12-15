# Jetson runtime interpretation

The retained scripts expose supported identity and runtime paths, including newer Orin/Thor naming. Older devices can remain a raw product_model with unknown generation/variant. Preserve that uncertainty rather than relabeling them from RAM size alone.

tegrastats values, NvMap totals, per-process entries and desktop-style nvidia-smi reports are different accounting surfaces. Record which source supplied GPU/memory values. Missing debugfs permissions or an absent utility do not mean zero utilization. Sysfs/debugfs paths and tegrastats formatting vary across L4T releases.

A bounded snapshot can show current pressure, temperature or a candidate service, not that stopping that service is harmless or that the same condition caused a prior regression. Reproduce under the actual workload and keep source/time before comparing. Read-only collection is separate from clocks, service policy and recovery actions.
