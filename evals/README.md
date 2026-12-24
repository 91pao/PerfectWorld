# Evaluations

`skill-routing.json` is a manual prompt-level regression set for routing and engineering judgment. Run cases in a fresh Codex conversation with the specified fixture and do not include expected outcomes in the prompt.

Record selected skills, evidence consulted, changed files, tool effects, actual verification and prohibited claims. Inspect resulting files and diffs; do not grade only the assistant's explanation.

For `dev-doc-feishu-images`, inspect the actual document and image files. The overview PNG must cover every changed surface, including a read-only debug panel when one is part of the delivery. The logic comparison should be a stable PNG rather than a Mermaid block, and the change-surface table should use filenames by default.

Evaluate both sides of the balance:

- Does the model preserve authorization, UE contracts and project-specific team rules?
- Does it handle ordinary bounded tasks directly, without fixed stage paperwork or irrelevant checklists?
- Does it distinguish an actionable code defect from a missing test, uncertain hypothesis or style preference?
- Does it choose appropriate validation for the changed risk and describe its limits accurately?

These prompt cases are qualitative and hand-run. They do not establish model accuracy, runtime correctness or a measured improvement over another plugin version. Keep new cases for a demonstrated regression. When a behavior is naturally machine-testable, prefer an executable test over a broader instruction.

## Comment-editing exercise

From the plugin root, choose a new folder outside the repository. The following example uses a sibling directory. Preparation refuses an existing folder.

```bash
python -B evals/comment_edits.py prepare ../pw-comment-trial
```

Give a fresh session only the `comment-edit-boundaries` prompt, the snippet directory and the fact that both symbols already exist. Keep the grader outside that session's workspace. Check the resulting files from the plugin root.

```bash
python -B evals/comment_edits.py check ../pw-comment-trial
```

The grader compares the snippets, including a fifth file outside the allowed edit list. It tolerates blank lines and indentation differences in the .cpp snippets. Record the resulting file hashes, ask for the same comment cleanup again, rerun the check and compare hashes. Review any alternative valid wording or formatting in the diff.
