# ADSS notes

## 2026-12-07 initial review

- Seeded A7LBL2/ADSS with `just fetch-gene LEIDO ADSS`. The GOA file had eight rows, all electronic: InterPro/UniRule/PANTHER/TreeGrafter/UniPathway calls for ADSS activity, nucleotide/GTP/Mg2+ binding, broad cytoplasm, purine nucleotide biosynthesis, de novo AMP biosynthesis and IMP metabolic process.
- Deep research through Falcon with the Perplexity Lite fallback was unavailable because only the `claude_code` provider was configured, so I wrote `ADSS-deep-research-manual.md` instead.
- Cached PMID:23404497, PMID:23845934, PMID:38676997 and PMID:39462612 for ADSS-specific genetics and biochemical support. PMID:23404497, PMID:38676997 and PMID:39462612 were abstract-only in the repository cache; PMID:23845934 had PMC full text.
- PTHR11846 already contains PAINT IBDs at `PTN000217844` for cytoplasm, adenylosuccinate synthase activity, de novo AMP biosynthetic process and IMP metabolic process. The PTHR11846 family review treats ADSS activity and the IMP-to-AMP process as family-wide, and A7LBL2 is in `PTHR11846:SF0`. The PANTHER-derived GO_REF:0000118/GO_REF:0000120 rows are therefore sound for ADSS; the missing GO-Central IBA rows look like the known L. donovani terminal-export/scope gap rather than a missing PTHR11846 PAINT node.
- Used the L. donovani cytosolic-localization statement in Boitz et al. 2013 to add `GO:0005829` cytosol and to mark the existing broad eukaryotic `GO:0005737` cytoplasm row `TOO_GENERAL`.
