# Matched database and query analysis

Discover the actual installed CLI and existing database metadata. Check source root/revision, language, architecture/configuration where applicable and extraction/build mode before reuse. A stale database can answer the wrong source question precisely.

For a supported compiled build, the general shape is `codeql database create DB --language=cpp --source-root=SOURCE --command=BUILD_COMMAND`. BUILD_COMMAND must represent the maintained build in the intended environment and force the relevant compilation; choose its working directory explicitly. Do not clean or reconfigure an unrelated/shared build to satisfy extraction. Supported no-build modes are release/language-specific alternatives with their own fidelity limits.

Check extraction diagnostics and representative project files/functions, including generated owners that matter. Do not apply a universal file-count or error-ratio threshold as a substitute for knowing whether the target was extracted. Check `codeql resolve queries LOCAL_SUITE` yields the intended nonempty set. Local query/model packs must match their dependencies and the selected CLI/database.

Run the selected local query or suite with task-appropriate memory/thread limits and preserve raw SARIF/logs. Model sources, sinks, propagation and sanitizers from actual API semantics. A sanitizer name alone does not establish that it validates the relevant value/unit. Test models against a known-positive and allowed-negative example. Compare scans only when source/configuration, query selection and extraction coverage are accounted for.
