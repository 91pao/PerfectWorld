# Final Review

Use a focused final check before delivery. Re-read the latest diff and compare it with the request.

1. Compare the actual files and hunks with the latest requirements, including any narrower file or author scope. Did earlier assumptions leak into the code, tests or explanation? Preserve unrelated work.
2. Could the changed contract break an active caller, Blueprint override, configuration or saved asset?
3. What is the most credible failure or regression path? Check that path at a level available in the environment.
4. Are newly introduced responsibilities, state and dependencies justified by the actual requirement? Prefer low total complexity, not a line-count target.
5. Were the requested checks run? Label source, syntax, build, editor, PIE, network and package evidence accurately. Missing runtime access is a limit, not itself a defect.
6. Could a clearer representation avoid manual synchronization? If several paths enforce the same rule, check the boundary through each affected path and the next operation that could expose stale state.
7. Check changed comments for a clear purpose, local punctuation and redundancy. Remove stale probes, registrations, includes, imports or references introduced by this change.
8. For author markers, compare the enclosing code before and after the diff against `ue-comment-log-rules.md`. Check both coverage and balance. Look for split expressions, reopened or empty ranges at the end, accidental changes to other authors and new pairs in headers.

For shared resources, match the affected directions and stages in `ue-architecture.md` to actual assertions. For shared imports, use `ue-edit-safety.md`. Do not inflate missing evidence or subjective preferences into P1/P2 findings.

Conclude only for the inspected scope. State changed files and behavior, actual verification, and material gaps. Do not claim independent review, runtime behavior or a clean build without evidence.
