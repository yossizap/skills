# Alloy ownership controls

Use an official Alloy distribution compatible with its Java API and Java runtime. From this example directory, set ALLOY_JAR to its absolute path and run:

```sh
javac -cp "$ALLOY_JAR" -d /tmp/alloy-check-classes CheckModels.java
java -cp "$ALLOY_JAR:/tmp/alloy-check-classes" CheckModels leases.als leases_bad.als
```

On Windows use the platform classpath separator. Both nonempty run commands must be SAT. The correct uniqueness check must be UNSAT (no counterexample in scope four); the faulty check must be SAT. The checker throws for a mismatched outcome or missing commands. These results concern these finite structural models and do not establish implementation correctness or temporal liveness.

With Java 11 source-file compilation available, the tested alternative avoids a separate javac command:

```sh
java --class-path "$ALLOY_JAR" CheckModels.java leases.als leases_bad.als
```

The example was exercised with official Alloy 6.0.0 under Java 11. Official Alloy 6.2.0 requires Java 17; match the selected distribution rather than silently changing the system JDK. The JAR is an external prerequisite.
