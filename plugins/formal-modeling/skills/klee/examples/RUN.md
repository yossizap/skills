# Symbolic sign controls

Compile/run as described in SKILL.md using a matching KLEE/Clang/runtime. Repeat with `-D BAD_VARIANT` and a new output directory. Expect the faulty zero case to emit an assertion error and a test with named object x equal to zero. Inspect the `.err` file and test object; process exit alone is not the oracle. Replay that input against the real target or a compatible native harness. The correct control should finish its small constrained paths without assertion errors. No KLEE executable or runtime is bundled.
