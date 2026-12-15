# Persisted and public interfaces

Locate the canonical schema, registry, public signature, or wire definition.
Identify readers, writers, generated types, validators, examples, fixtures,
resource packaging, and any CLI or MCP projection before changing its shape.
Generated types do not validate untyped runtime responses.

Treat incompatible persisted shapes as an explicit versioning or migration
decision. Use the existing policy for unknown fields, defaults, aliases, and
deprecations; do not silently accept multiple incompatible interpretations.
Distinguish lossless storage from derived operational policy.

Cover a representative valid value and a meaningful rejected value. Check
round trips, missing versus empty inputs, boundary units/time origins, stable
identities, and old-reader/new-writer behavior where compatibility is promised.
For package changes, exercise installed imports and resources from outside the
checkout so an editable install or working directory cannot mask missing files.

Regenerate exported catalogs, type stubs, examples, or API references through
their owner and check freshness. Avoid refreshing unrelated generated output.
