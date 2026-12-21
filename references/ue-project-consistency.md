# Cross-system decisions

Start with the owner of the behavior and a relevant production path. Compare responsibilities, timing and configuration. Team rulings and active overrides can matter more than the number of examples. A credible owner and a verified gap can justify an extension without an exhaustive survey.

- **Abstraction and ownership.** For a manager, subsystem, interface, cache or framework, identify the current owner's gap and actual consumers. What capability would disappear if the layer were removed? Compare extending the owner with extracting the responsibility. Include who owns and invalidates state, dependencies added and removed in both directions, and ongoing maintenance.
- **Data and lookup.** Check maintained authoring references before adding discovery, polling or caches. Compare alternatives using actual scale, correctness and maintenance costs. For configuration in a separate repository, name the real landing file and any dependent change.
- **Visible state.** Trace who creates, persists, acknowledges and clears the state. Two views of one status normally share its identity. Showing a badge alone does not authorize acknowledging it. A different presentation rarely needs a new save field or RPC.
- **Integration.** Check relevant links between trigger, owner, readers and cleanup. Resolve conflicting evidence before changing the dependent contract. If evidence is inaccessible, state what depends on it. A hypothetical design can still be discussed with its assumptions.
- **Verification.** Exercise the environment implicated by the change. Consider World Partition, editor-only paths, packaged games, client/server or Lua overrides when they differ. Check the final saved asset and import source for mixed code/data delivery.

For analogous authoring or state bugs, see `ue-incident-cases.md`.
