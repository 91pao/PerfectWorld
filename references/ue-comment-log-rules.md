# Project conventions

Follow explicit user and project conventions. For PerfectWorld, default to short Chinese single-line comments without a final `。` or `.`. Keep punctuation in code, quoted text, multi-sentence documentation and log messages. Apply the author rules below to PerfectWorld work or when requested.

## Comments that survive the change

Reuse a clear comment. In headers, describe how to call the API or configure a property, including units and boundaries when relevant. In an implementation, explain the reason for a surprising decision in the vocabulary of the feature.

Omit narration of this edit, previous implementations, ticket-specific workarounds and explanations that repeat the code. If a workaround is still necessary, state the enduring constraint and when it can be removed. Keep exposed property and function tooltips useful to designers.

```cpp
// 等待投放时玩家可能靠近，首名成员生成前再检查队伍中心
```

## Author markers

- Establish ownership at the edited block. A longer, contiguous piece of changed logic inside another developer's existing `.cpp` implementation may use one author pair. A short fragment does not need a pair. Skip headers, other file types, new files, new standalone functions or classes, the requester's own code and uncertain ownership.
- Judge the whole operation, independent of how many lines the diff shows. A lone argument, enum entry, counter, expression term, include or wording change needs no pair. Keep one expression together. Several adjacent branches that form one complete guard, callback or state transition are one block and may be marked together.
- Read the enclosing markers on both sides of the hunk. Reuse existing coverage. Never nest or wrap a marked block. Never close and reopen another author's range to insert your own. At a function or file end, a closing brace, blank lines or comments alone do not warrant a new range.
- When an eligible uncovered block first needs a marker and the current task has not supplied an author, ask who the author is. Do not use `ppz`, a previous task, repository history, or an example as the default. Once the user confirms an author, reuse that spelling for every eligible block in the task and on resume.
- Wrap only the contiguous changed lines. Extend an adjacent pair by the same author when possible. Merge duplicate, overlapping, adjacent or nested ranges by the same author into one outer pair, including across blank lines. Keep useful feature comments. Do not span unrelated code, functions or another author's range.
- Limit routine cleanup to touched ranges. When asked to clean old comments, intersect the requested files, authors and kind of edit. Remove obsolete pairs, including authorized legacy header markers, while keeping useful documentation. Protect other authors' text and boundaries, ambiguous attribution and unrelated edits. A second pass should produce an empty diff.

Use bare `begin` and `end` lines with the confirmed author and local spacing, for example `// <作者> begin` and `// <作者> end`. Put a needed explanation on its own line. Do not put a change summary after `begin`; the pair is an ownership boundary, not a commit message.

```cpp
//<作者> begin
if (Handle != ActiveHandle)
{
    return;
}
//<作者> end
```

For example, when adding the last term inside a colleague's range, keep the surrounding markers in place. Inserting `// Lin end`, `// ppz begin`, `// ppz end`, `// Lin begin` would split one expression and leave a redundant range.

```cpp
return NoPathCount
    + InterGroupConflictCount
    + PlayerProximityCount;
```

## Diagnostics

Follow equivalent production paths. Expected absence or cancellation may be quiet. Preserve actionable evidence for unexpected failures at the owning boundary. Avoid duplicate high-frequency logs, sensitive data and silent defaults that hide broken invariants.
