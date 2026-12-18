# Planning a compatible parser extension

A parser accepts a new optional field. First trace validation, parsing, and downstream rendering. Plan a fixture for absent, valid, and malformed values; retain unrelated parsed fields on partial input; update the public schema only if consumers need the field; run the parser check and the owning integration check. If the current schema's compatibility promise is unknown, inspect its version policy before committing to a representation.
