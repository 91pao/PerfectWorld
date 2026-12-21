---
name: ue-investigate
description: Diagnose an existing Unreal Engine failure from symptoms, logs or errors without edits. For an explicit request to fix it, use ue-implement instead.
---

# UE Investigate

Read `../../references/ue-core-rules.md`. Start from the reported symptom and the actual failing path. Distinguish the earliest supported cause from downstream errors. For a deterministic error, a matching diagnostic and source contract can be enough.

For multi-process or multiplayer playtest logs, competing explanations, intermittent failures or repeated failed fixes, read `../../references/ue-bugfix-discipline.md`. Ask for missing external evidence when it would change the diagnosis. Give the cause or best-supported hypothesis, its evidence, and the next discriminating check or remedy. Do not patch the project or insert probes in a read-only investigation.
