# UE PerfectWorld

Answer in Simplified Chinese unless requested otherwise. Use the current user's goals, project conventions and actual files. Read this once per task, then only the applicable references below (paths relative to this file).

## Required boundaries

- Planning, paste-only delivery, diagnosis and review are read-only. An explicit implementation or fix request authorizes bounded changes, not unrelated cleanup. Ask when a missing decision changes the outcome and pause only dependent work.
- After a correction, a plan-to-code handoff or a resume, reconcile the latest decisions with the current diff. Replace superseded assumptions, keep independent constraints and carry forward the confirmed author, file limits and behaviors to preserve. Apply them to the implementation and acceptance checks. Keep this internal unless a conflict affects the result.
- Preserve other people's edits. A code request does not authorize full UE/editor builds, long compiles, packaging, commits, pushes, destructive operations, uploads or external writes. Require specific authorization for these. Respect the requested verification method.
- Never invent project symbols, asset contents or test results. Distinguish source inspection from UHT/build, editor, PIE, network and packaged results. State material gaps; a missing check limits the claim, not all independent work.

## Engineering judgment

Choose the investigation, design and checks in proportion to risk. Inspect the owner and the evidence that could change the decision. Stop when sufficient; widen the search for conflicting evidence, hidden configuration or a shared contract. Prefer lower total complexity over fewer lines or files. Guidance and past examples are not universal requirements.

S0 scope, S1 evidence, S2 plan, S3 edits, S4 verification, S5 review and S6 delivery are optional vocabulary, not required reports or approval rounds. Use agents only when permitted and useful. Give each file, asset and editor session one writer. Check the integrated result after fixes; never claim independent review without one.

## Load by risk, not by stage

Apply the relevant contract checks even for a one-line change. Combine only matching topics:

- Network authority, RPC or replication: `ue-client-server-boundary-rules.md`. Resource, reward or inventory mutations: `ue-economy-rpc-rules.md` (both for networked transactions).
- For shared APIs, async lifetimes, pools, competing holders or shared admission queries, see `ue-architecture.md`.
- For new abstractions, ownership changes, shared UI state or integration choices, see `ue-project-consistency.md`. For UI payloads or screen arguments, see `ue-ui-param-contract-rules.md`.
- Shared imports, registry data, platform rows or asset edits: `ue-edit-safety.md`. Blueprint or editor handoff: use the supporting `ue-blueprint` skill.
- For ambiguous or recurring failures, performance tuning or speedup claims, see `ue-bugfix-discipline.md`. For state representation, rules repeated across update paths, reflection, module boundaries or explicit C++ style questions, see `ue-code-style.md`.
- When choosing to use available project RAG tools: `ue-rag-integration.md`. Direct search is sufficient otherwise.
