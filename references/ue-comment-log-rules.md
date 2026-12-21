# Project conventions

Follow explicit user and project conventions. For PerfectWorld, default to short Chinese single-line comments without a final `。` or `.`. Keep punctuation in code, quoted text, multi-sentence documentation and log messages. Apply the author rules below to PerfectWorld work or when requested.

## Comments that survive the change

Reuse a clear comment. In headers, describe how to call the API or configure a property, including units and boundaries when relevant. In an implementation, explain the reason for a surprising decision in the vocabulary of the feature.

Omit narration of this edit, previous implementations, ticket-specific workarounds and explanations that repeat the code. If a workaround is still necessary, state the enduring constraint and when it can be removed. Keep exposed property and function tooltips useful to designers.

```cpp
// 等待投放时玩家可能靠近，首名成员生成前再检查队伍中心
```

## Author markers

- Establish ownership at the edited block. Mark a coherent new or changed piece of logic inside another developer's existing `.cpp` implementation, such as a guard with its failure handling. Skip headers, other file types, new files, new standalone functions or classes, the requester's own code and uncertain ownership.
- A lone argument, enum entry, counter, expression term, include or wording change needs no pair. Judge the whole operation, independent of how many lines the diff shows. Keep one expression together.
- Read the enclosing markers on both sides of the hunk. Reuse existing coverage. Never nest or wrap a marked block. Never close and reopen another author's range to insert your own. At a function or file end, a closing brace, blank lines or comments alone do not warrant a new range.
- Only ask for a missing signature once an eligible uncovered block needs one. Reuse the confirmed spelling on resume. Never infer the signature from history or another marker.
- Wrap only the contiguous changed lines. Extend an adjacent pair by the same author when possible. Merge duplicate, overlapping, adjacent or nested ranges by the same author into one outer pair, including across blank lines. Keep useful feature comments. Do not span unrelated code, functions or another author's range.
- Limit routine cleanup to touched ranges. When asked to clean old comments, intersect the requested files, authors and kind of edit. Remove obsolete pairs, including authorized legacy header markers, while keeping useful documentation. Protect other authors' text and boundaries, ambiguous attribution and unrelated edits. A second pass should produce an empty diff.

Use bare `begin` and `end` lines with the confirmed author and local spacing. Put a needed explanation on its own line.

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
