# Mouse Zdhhc5 (Q8VDZ4) review notes

Reviewed 2026-12-23 alongside human ZDHHC5 (the two are orthologues; shared verdicts were settled once and kept
consistent). No provider deep-research file was present. PANTHER was unreachable, so no `Zdhhc5-phylo.yaml` exists
and no PAINT node placement is asserted.

## Mouse-specific evidence

- **Spermatogenesis (ACCEPT, IMP).** Zdhhc5-knockout males are completely infertile with defective spermiogenesis, and
  the paper supplies a mechanism rather than a bare phenotype [source: PMID:41182177 "We also found that ZDHHC5 mediates IFT81 palmitoylation, regulates IFT81 in round spermatids, and links to sperm tail malformations."]. The same paper gives the
  Golgi IDA, which is why the mouse Golgi rows are ACCEPTed while the human (propagated) Golgi rows are non-core.
- **Fatty acid transport (non-core).** Adipose-specific Dhhc5 knockout mice have reduced fatty-acid uptake and cold
  intolerance [PMID:30605677]; ZDHHC5 acts upstream by palmitoylating CD36, so the transport process itself is not its
  work.
- **Flotillin-2 (PMID:22081607), delta-catenin (PMID:24562000), SSTR5 (PMID:21820437), GRIP1b (PMID:22325201)** supply
  the direct mouse/rodent acyltransferase evidence.
- **Pyroptosis (ACCEPT).** Mouse BMDM knockdown of Zdhhc5 suppresses LPS/nigericin pyroptosis
  [source: PMID:38530158 "Zdhhc5 siRNA, but not Zdhhc9 siRNA, significantly suppressed pyroptosis in mBMDMs"], and Zdhhc5-null
  mice are defective in NLRP3 inflammasome activation [PMID:38092000].

## MGI orthology transfers (GO_REF:0000119)

Most restate claims that have mouse evidence of their own and are kept. Three could not be traced to any donor row in
the human GOA release behind this review and are left **UNDECIDED** with a `propagation_review`:

| row | term | why |
|---|---|---|
| 3 | `GO:0005654` nucleoplasm | no nucleoplasm row on human ZDHHC5 (QuickGO, 2026-12-23); implausible for a multi-pass membrane enzyme. A `WRONG_WITH_FROM` / CHECK source defect is filed to MGI. |
| 41 | `GO:0051604` protein maturation | no donor row; S-acylation is a modification, not precursor maturation |
| 48 | `GO:0070534` protein K63-linked ubiquitination | UniProt has ZDHHC5 *recruited by* K63 chains on RIPK1, not making them; the RIPK1 paper (PMID:39471814) is not cached |

`GO:0030163` protein catabolic process was kept as non-core instead of parked: the NOD2/p62 study (PMID:35066577) gives
it a real, if indirect, basis.

## Action pattern

ACCEPT for plasma membrane, Golgi, acyltransferase activity, palmitoylation processes, NOD1/NOD2 and inflammasome
rows and spermatogenesis; KEEP_AS_NON_CORE for synaptic/dendritic and phagosomal rows, fatty-acid transport, MDP and
antibacterial responses and the catabolic row; TOO_GENERAL for `GO:0016409` and `GO:0016020`; REMOVE for the three bare
protein-binding rows (Sstr5, Golga7b, GOLGA7).
