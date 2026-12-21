# Shared contracts and lifetimes

Use the sections that match the changed behavior. If a public contract changes, follow affected consumers, including old entry points and runtime overrides. Compare preconditions and timing with a working caller. Keep domain reactions in the caller and shared state with its owner.

## Async and pools

- Test the transitions that can invalidate the design. A cache hit can complete before binding. Loading can fail, be cancelled or outlive its owner. A new acquisition can receive an old callback. A single use must not initialize twice or wait forever on failure.
- Identify what retains a loaded asset until first use. Check that recycling clears pending requests, delegates, timers and transient state. A weak pointer alone cannot identify which use of a live pooled component owns a callback.
- Prefer the existing completion signal for one-time transitions. Tick can own continuous updates. Choose expiry, renewal or explicit completion from the actual lifetime contract. Check behavior if progress stops or the owner disappears.
- After partial success, track each acquired resource to its owner. On failure, cancellation, interruption or timeout, verify each resource is released exactly once or transferred to another owner. After reuse, a late callback must neither revive the old request nor release the new owner's claim.

## Shared occupancy (Claim Audit)

For changes to shared occupancy, budgets or admission, even a read-only query, identify the **actual holder entry × requesting entry × critical holder stage**. Include legacy and delegated paths, reversed roles where supported, and distinct requests through the same entry.

When writing tests, parameterize the reachable combinations affected by the change. Make each holder's contribution observable against a control without it. Assert the count or decision that would change if that contribution were lost. An unrelated limit can mask a wrong count. Keep a simple case direct.

Distinguish query assertions on constructed state from exercising real acquisition, release and reacquisition. Where available, check cleanup after completion or early exit before any unrelated request can reset state, then try reacquiring. Report untested paths separately from demonstrated conflicts or blocks.

For similar incidents only, see `ue-incident-cases.md`. Their remedies depend on the specific contract.
