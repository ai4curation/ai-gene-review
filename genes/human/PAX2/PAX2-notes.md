# PAX2 review notes

## Deep research attempts

- 2026-12-01: `just deep-research human PAX2 --provider perplexity` could not run because the local `deep-research-client` exposed only the `claude_code` provider.
- 2026-12-01: `just deep-research human PAX2 --provider claude-code` also failed immediately because the `deep-research-client` Claude Code provider was not logged in.

## Curation notes

- 2026-12-01: PAX2 was reviewed as one of the unreviewed human members of PTHR45636 with PAX5 and PAX8; PAX4, PAX6 and PAX7 were already reviewed on `main`.
- `just paint-losses human PAX2` reported no IRD or IKR losses along the PAX2 lineage, so the PANTHER rows were judged on the terms and local evidence rather than on a newer PAINT loss.
- The core molecular function was kept at paired-domain, sequence-specific RNA polymerase II transcription-factor activity, supported by promoter-binding studies at WT1, WNT4, WNT5A, NAIP and hBD1. Kidney, ureteric, optic and nervous-system development rows from mouse ISS or expression-only human evidence were kept only where the cached text supported the specific term and otherwise left `UNDECIDED`.
- The two Bardet-Biedl centriolar rows and the HPA nucleoplasm row were left `UNDECIDED`: PAX2 is an established nuclear transcription factor, but the local cache did not expose the exact high-throughput localization evidence.
- 2026-12-02 round 9 follow-up: the HPA nucleoplasm row is now accepted by family precedent for soluble nuclear PAX transcription factors; the mouse Pax2 inner-ear row and high-glucose response are kept as non-core once their supporting evidence was inspected; and metanephros development is treated as the core human renal program because the definitive kidney is metanephric, with mouse Pax2/Pax8 nephric-loss evidence and human fetal-kidney PAX2 expression attached directly to that row and to `core_functions`.
