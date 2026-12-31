# GBGT1 review notes

Reviewed as the human GBGT1/Forssman branch of PTHR10462.

- `just fetch-gene human GBGT1` seeded 9 GOA rows.
- The common reviewed human GBGT1 sequence is not a demonstrated Forssman
  synthase. PMID:10506200 reports no detectable Forssman synthase activity after
  transfection of human FS cDNA, while PMID:23255552 shows that the rare
  Arg296Gln FORS blood-group allele can reactivate human Forssman antigen
  synthesis.
- The `PTN000049052` Forssman IBD is sound for active mammalian GBGT1 enzymes
  such as mouse and dog, but it over-propagates to canonical human `Q8N5D6`.
  The family review requests an IKR on the human GBGT1 leaf `PTN002470896`.
- A 2026-12-03 PANTHER treeinfo check for PTHR10462 confirmed that
  `PTN002470896` is the `Q8N5D6` human GBGT1 leaf and sits below
  `PTN000049052` in the PANTHER 19.0 compact tree.
- The PINC TAS `GO:0009247` row from PMID:10506200 asserts glycolipid
  biosynthesis from a paper whose accessible abstract reports mRNA expression
  plus absent human FS activity. The row is marked over-annotated rather than
  deleted because UniProt also records a possible, unestablished alternative
  glycosphingolipid-metabolism function.
- Generic GT6-domain process and hexosyltransferase mappings remain plausible
  but unsupported for the common human protein, so they are marked
  over-annotated rather than confidently deleted.
- The PTHR10462 vesicle IBA at `PTN000049004` overpropagates a single rat
  A3galt2 seed at `PTN000049140`, and the GBGT1-specific phylo extract places
  that seed as a distant SF33 paralog of human GBGT1.

No production GO-CAM in `gocams/index.tsv` names `Q8N5D6`, and GBGT1 is not part
of a reusable two-step module reviewed in this PR.
