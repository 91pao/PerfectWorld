---
name: ue-blueprint
description: Support an Unreal Engine task involving Blueprint assets, UMG bindings, editor configuration or the C++/Blueprint handoff. Not a router for ordinary C++ work.
---

# UE Blueprint

Use `../../references/ue-core-rules.md` once with the primary task. Follow its editing boundary; this skill grants no additional permission.

Check where the behavior actually lives: native defaults, inherited properties, Blueprint overrides, Designer bindings, table data or runtime state. A source search cannot establish the contents of a binary asset. Prefer an existing exposed setting when it satisfies the request. Do not invent a C++ substitute for an uninspected binding.

For a handoff, identify the affected API, asset and editor action, how initialization or teardown interacts with binding, and what must be checked in the editor. Distinguish saved asset evidence from proposed settings. Do not edit binary assets as text.
