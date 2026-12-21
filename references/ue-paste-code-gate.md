# Paste-ready delivery

Use only when handing off code for manual application. Read `ue-edit-safety.md` for text, symbols and dependencies. For C++ snippets, apply the state and comment guidance in `ue-code-style.md`. If the target is missing, distinguish a general example from a verified patch.

Give each change a current file name and unambiguous location. Use stable ASCII anchors where encoding is uncertain. For multiple dependent hunks, show their order, the parts that must be applied together and removed symbols to check. Read the whole original function before replacing it, including trailing cleanup.

Supply complete code for the promised scope. Identify checks still needed after applying it. If asked to verify a manual application, inspect the resulting regions and residual references before drawing conclusions.
