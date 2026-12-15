# Bounded sum controls

Use a staged CBMC executable. Run the command in SKILL.md from this skill directory. Repeat with `-D BAD_VARIANT`. The correct implementation should satisfy the checked properties with complete unwinding; the faulty implementation should violate `sum matches independent reference`. An unwinding assertion, unsupported frontend or solver error is not that intended counterexample. Inspect the actual property and trace, and check a reachable nonzero input under the declared assumptions. No CBMC runtime is bundled.
