# Sources and adaptation

Original workflow written for this collection. It uses [Perfetto's native heap profiler guide](https://perfetto.dev/docs/data-sources/native-heap-profiler) for allocation-versus-RSS interpretation, [Android's native memory guide](https://developer.android.com/topic/performance/memory/guide/native-memory), [Android Studio's heap dump guide](https://developer.android.com/studio/profile/capture-heap-dump), and [Android's profile-type guide](https://developer.android.com/topic/performance/tracing/profile-types-overview). The [Perfetto agent skill design](https://github.com/google/perfetto/blob/main/ai/skills/README.md) informed routing by symptom. No upstream skill text or code is copied. Android-specific tooling is an optional branch; the core procedure applies to native processes on other systems.

Linux references include the [kernel proc guide](https://docs.kernel.org/filesystems/proc.html) and [KDE Heaptrack](https://github.com/KDE/heaptrack).
