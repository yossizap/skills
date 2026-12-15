# Bounded counter controls

Requires compatible SBY/Yosys and Z3. Run `./run.sh` in a fresh copy. The explicitly zero-initialized three-bit counter reaches five, violating the negative assertion within depth ten. The positive width-range invariant passes. The runner checks actual PASS/FAIL status; missing tools, ERROR or UNKNOWN do not count as an expected counterexample. These are bounded checks, not a CDC or liveness proof.
