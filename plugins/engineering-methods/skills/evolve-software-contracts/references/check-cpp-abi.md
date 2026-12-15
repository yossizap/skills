# Check a C or C++ library upgrade

Identify the supported binary consumers and which upgrade must work without rebuilding them. Capture old and candidate installed libraries, public headers, exported version map, SONAME, architecture, compiler, standard library ABI, packing flags and matching debug information. Compare like targets separately. Confirm each artifact's actual identity before comparing.

For ELF, start with the installed outputs. Keep the raw report and exit status. Inspect the installed abidiff manual for its bit flags before classifying a nonzero status.

```sh
readelf -d "$old" "$new"
readelf --dyn-syms --wide "$old" "$new"
abidiff "$old" "$new"
```

Check missing or reversioned exports, parameter and return type changes, public class layout, member offsets, alignment, virtual dispatch and ownership across allocation boundaries. Without type information a symbol-only comparison can miss a changed layout behind an unchanged mangled name. Record that limit. Review changed inline functions, templates and defaults separately for source consumers.

Run an unchanged old client against the old installation first. Switch only the runtime library and verify its loaded path. Exercise construction, a representative call and destruction across the boundary. For example, adding a field to a caller-allocated structure may leave exports unchanged while breaking the old client's allocation contract. Also rebuild a client against the new installed headers to check source compatibility separately.

Report affected clients and evidence for each break. Preserve compatibility with a shim where required or coordinate a versioned transition and rebuild. For an unexpected library selection, use `diagnose-cmake-linking`.
