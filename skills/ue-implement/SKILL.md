---
name: ue-implement
description: Implement or fix an Unreal Engine project feature when the user asks for changes, including applying an approved plan. Not for diagnosis, design, paste-only code or read-only review.
---

# UE Implement

Read `../../references/ue-core-rules.md` and `../../references/ue-self-review.md`. For code edits, including includes, read `../../references/ue-edit-safety.md` and `../../references/ue-comment-log-rules.md`. Chat patch formatting does not apply to direct edits.

Prefer one source of truth per fact. Derive inexpensive values on demand. Choose a clear representation that keeps related values consistent by construction. When several paths enforce the same business rule, prefer one decision or update in the existing owner.

Keep useful API comments and explain non-obvious constraints. For author markers, inspect the surrounding block. Only mark coherent logic in another developer's existing, uncovered `.cpp` implementation. Skip isolated expression edits and headers. Preserve other authors' ranges.

Confirm the relevant owner and existing behavior; give a short scope summary before editing. An implementation request covers diagnosis, in-scope correction and rechecking the result. Use a prior S2 when available, applying later corrections to both the code and regression checks.

Choose the simplest maintainable design for this requirement. A separate component can be better than another branch in an overloaded owner. Verify the behavior changed and the most likely regression on the final diff. Report the changed behavior, files and actual checks, including whether UE was built.
