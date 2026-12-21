---
name: ue-review
description: Review an existing Unreal Engine diff, patch or applied change for concrete regressions and contract violations. A review-only request never authorizes edits.
---

# UE Review

Read `../../references/ue-core-rules.md`. Inspect the actual change against the intended behavior and affected callers, including old paths that can bypass new checks. For a manually applied patch, verify material hunks and removed references against the current files when available.

Lead with actionable findings ordered by impact. Give location, triggering conditions, consequence and supporting evidence. A credible source-level path suffices; do not require runtime reproduction of a deterministic defect. Separate unverified coverage, questions and preferences from defects. A missing matrix row, absent earlier paperwork or unavailable PIE is not itself a P1/P2 bug.

If nothing actionable was found, say so for the inspected scope and note material limits. In an authorized implementation, send findings to the owner and review the corrected snapshot; as a reviewer stay read-only.
