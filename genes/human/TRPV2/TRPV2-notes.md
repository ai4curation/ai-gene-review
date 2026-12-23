# TRPV2 human review notes

## 2026-12-01 TRPV PTHR10582 family pass

- Seeded this review with `just fetch-gene human TRPV2` in the `codex/human-trpv-pthr10582-20261201` worktree.
- Deep research through Falcon with Perplexity fallback was unavailable because the deep-research client exposed only the `claude_code` provider in this environment; the manual synthesis is in `TRPV2-deep-research-manual.md`.
- PAINT loss diagnostics reported no IRD or IKR loss for the TRPV2 lineage.
- Reviewed every seeded GOA row independently and preserved each row's `supporting_entities`; identical GO terms from different rows were kept as distinct `existing_annotations` entries.
