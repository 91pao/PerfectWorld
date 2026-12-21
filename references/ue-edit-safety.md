# Editing UE projects

Preserve encoding, line endings and unrelated edits. Reread suspicious Chinese text with explicit UTF-8 before judging corruption. Use stable anchors and verify touched text after editing. Check the final diff for lost cleanup, stale registrations and remaining consumers of removed APIs.

Verify new references, signatures, access and dependencies using reliable evidence. Inspect the implementation when parameter semantics or ordering are unclear. For a first include, verify the exported header and module visibility directly. A prior identical include is optional.

## Shared imports and assets

Before importing or copying data, inspect row type, keys, platform overrides, fallback fields, registration and each asset's source. Check for shared mutable importer state and row replacement. Keep recoverable originals for destructive imports. Use a single writer and verify old rows, unrelated fields, intended additions, each import source and repeat-run behavior before saving. A successful API return alone cannot confirm preservation.
