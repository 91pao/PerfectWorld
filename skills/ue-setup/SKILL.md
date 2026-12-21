---
name: ue-setup
description: Inspect the current workspace for an Unreal project and optional UE retrieval tools after installing the plugin. Does not change Codex or project configuration.
---

# Workspace Check

Check the current workspace and its parent directories for a `.uproject`; do not scan unrelated drives. Report the project path if found.

Report whether `ue_rag_*` tools are available and, if available, inspect index status before relying on retrieval. RAG is optional; use direct project search otherwise. Do not build an index.

Setup is read-only. Do not modify Codex concurrency, project configuration, or files. Report only what was verified.
