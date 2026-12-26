# Deep-research backfill plan

Untracked working note for the repo owner. Not repo content; not staged, not committed.

## Why this exists

The parallel curation campaign of 2026-12-24/26 was told by the coordinator session
that no deep-research provider worked in these containers. That was wrong. The
conclusion came from confirming that no `PERPLEXITY_API_KEY`, `FUTUREHOUSE_API_KEY`
or `OPENAI_API_KEY` was set, without enumerating the available recipes.

A working provider exists and needs no extra key:

```
just deep-research-claude-code <organism> <GENE>
```

`project.justfile:653` -> `scripts/deep_research_wrapper.py <organism> <gene> claude-code`.
It uses the local Claude Code login and takes roughly three minutes per gene. Proven in
PR #10073, which carries real `NLRC4-deep-research-claude-code.md` and
`NAIP-deep-research-claude-code.md` files.

`deep-research-openscientist` is dead: 11 jobs, 55 minutes, no output. Do not retry it.

## Genes with NO provider research file (verified against each branch)

Antigen presentation, PR #9589 (`claude/antigen-presentation`) - 9 confirmed, 4 more pending:
TAP1, TAP2, TAPBP, CIITA, ERAP1, ERAP2, CTSS, HLA-DMA, HLA-DMB  (all human)
pending when they land: HLA-DRA, HLA-DRB1, HLA-A, HLA-B

ClinGen, PR #9592 (`claude/clingen-undecided-tgfb`) - 6, all human:
TGFBR1, TGFBR2, BMP4, BMP10, HEY2, GJA5

AMR, PR #9588 (`claude/amr-draft-completion`) - 15 confirmed, 15 more pending:
ECOLX/hph, BACSP/knt, STAAU/ant, PSEAI/strB, STAAU/apmA,
ECOLX/mcr-1, ECOLX/mcr2, AERME/mcr-3, SALSP/mcr-4,
ECOLX/rmtE, KLEPN/rmtD, KLEPN/rmtF,
AERER/ermA, BACFG/ermF, BACAN/ermJ

GO tracker, PR #9587 - mostly NOT affected. SIRT1, SIR3 and SIR4 already carry
falcon research (SIR3/SIR4 also carry SGD descriptions). ARATH/VIN3 has none;
VRN5 and the Elba genes not yet checked.

Not affected: the innate-immunity set (PR #10073) - all 16 genes already have
`-deep-research-claude-code.md`.

## Sequencing

Run this AFTER the current PRs merge, not into them. Regenerating into a green PR
would churn it, and CLAUDE.md says to generate missing research rather than
regenerate over existing output. Each gene here has none, so generating is the
sanctioned case.

Per gene: `just deep-research-claude-code <org> <GENE>`, then re-read the review
against the new file and correct anything it contradicts. A backfilled file that
nobody reads against the review is not worth committing.

Keep one PR per owned slice. Do not hand-write a file under a provider name.

## Known cost

These reviews were written with synthesis placed in `<GENE>-notes.md` instead,
which the sessions correctly did rather than fabricating a provider file. The
adjudications themselves rest on UniProt, cached full texts, phylo extracts and
GO/QuickGO lookups, all of which are recorded per row. The gap is missing
corroboration, not unsupported claims.
