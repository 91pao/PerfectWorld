# Ambiguous failures

Follow the exact symptom. When multiple explanations fit, pick the cheapest observation that distinguishes them. Check the active binaries, Lua override, asset version or import source when they could explain a source/runtime mismatch.

When the same symptom survives a patch, revisit the owning contract. If a new downstream failure appears, check whether the original failure is still reachable. A retry, delay or guard needs a reason grounded in that contract.

For delayed actions, distinguish the action's captured identity from mutable current selection. For a multi-stage request, follow a stable identifier across the relevant transitions, including cancellation and late callbacks.

During authorized changes, keep temporary probes identifiable and remove only your own probes after use unless asked to retain them. Report what was actually reproduced.

## PIE and multiplayer logs

- Identify the requested run by map, session and time window. Use startup and world records to assign editor, server and client roles. Include matching rotated logs and keep older runs separate. Align clocks before comparing events across processes.
- Check server joins, disconnects and relevant player state at the time of the feature. Launched windows alone cannot establish multiplayer coverage.
- Follow a request and its affected actors past the first warning. Compare the diagnostic deadline with scheduled retries, later acceptance, observed progress and terminal outcomes. A move accepted by the controller only establishes acceptance. For example, a missing path sampled during a retry delay can coexist with a real pause and later movement.
- Report which requested conditions the logs demonstrate. Identify the missing observation for uncertain causes or untested cases. Link the decisive events and keep unrelated client failures distinct from the feature timeline.

## Timing and performance

Choose a baseline and compare equivalent workloads and build settings. Check observable results, including ordering and side effects where relevant. Separate algorithmic complexity and operation counts from measured runtime changes. Without comparable timings, label any predicted speedup as a hypothesis.
