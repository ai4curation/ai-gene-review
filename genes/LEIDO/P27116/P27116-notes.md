# P27116 / DCOR_LEIDO review notes

Deep-research provider status: `deep-research-falcon` could not run Falcon or
perplexity-lite in this checkout because the local provider registry exposed
only `claude_code`; the campaign also disallows sub-workers. I therefore used
UniProt's curated P27116 record plus manual reading of the cached primary
publications.

## Literature

- Kaur et al. 1986 (abstract only; no PMC full text) showed that DFMO treatment
  of continuously cultured *L. donovani* promastigotes depleted putrescine and
  spermidine and that 10 micromolar putrescine reversed DFMO growth inhibition
  [source: PMID:3098971 "The effects of DFMO on the growth and the intracellular polyamine pools can be reversed completely by the addition of 10 microM putrescine to the culture medium."]. This supports the ODC-to-putrescine
  pathway in cells, although not P27116 directly because it predates cloning of
  the gene.
- Hanson et al. 1992 (abstract only; no PMC full text) cloned the DFMO-amplified
  *L. donovani* ODC gene and identified a 707-aa ORF with the kinetoplastid
  N-terminal extension [source: PMID:1339439 "The nucleotide sequence of a 4.5-kilobase DNA fragment encompassed an open reading frame encoding 707 amino acids (Mr = 77,350)."].
- Osterman et al. 1994 (abstract only; no PMC full text) compared mouse,
  *T. brucei*, and *L. donovani* ODCs and reported L. donovani-specific
  substrate-binding/dimer behavior [source: PMID:7947774 "Cross-species heterodimers were not formed between either T. brucei or mouse ODC and L. donovani ODC."].
- Dufe et al. 2007 (PMC full text) measured *L. donovani* ODC kinetics and
  APA/DFMO inhibition relative to human ODC, confirming ODC turnover by the
  Leishmania enzyme [source: PMID:17407445 "The K m and k cat reported here for L. donovani ODC are similar to the values reported earlier by Osterman et al."].
- Jiang et al. 1999 (abstract only; no PMC full text) deleted both *ODC*
  alleles in *L. donovani* and showed that the resulting mutants deplete
  putrescine in polyamine-free medium and require putrescine or spermidine
  supplementation [source: PMID:9920931 "Growth of Deltaodc cells in polyamine-deficient medium resulted in a rapid and profound depletion of cellular putrescine pools"].
- Boitz et al. 2009 (abstract only in the repository cache, despite a PMC
  identifier) reconstructed *odc* null alleles in a virulent *L. donovani*
  background and showed putrescine-dependent growth, macrophage and mouse
  attenuation, and episomal rescue [source: PMID:19064633 "The compromised infectivity phenotypes of the Deltaodc knockouts in both macrophages and mice were rescued by episomal complementation of the genetic lesion."].

## PANTHER and PAINT

P27116 is a reviewed PANTHER `PTHR11482:SF6` ODC member. The PTHR11482 family
review scopes `GO:0004586` ornithine decarboxylase activity to SF6 and the other
ODC subfamilies, away from the inactive antizyme-inhibitor branch. The cached
`PTHR11482-paint.tsv` places PAINT IBD rows at PTN000159726 for:

- `GO:0005737` cytoplasm
- `GO:0004586` ornithine decarboxylase activity
- `GO:0009446` putrescine biosynthetic process

Candidate IBA scope query, not an asserted PAINT placement defect: P27116 is a
reviewed PANTHER PTHR11482:SF6 ODC member, and PTHR11482 has PTN000159726 IBD
rows for cytoplasm, ornithine decarboxylase activity, and putrescine biosynthetic
process, but no GO-Central IBA row was exported for this L. donovani accession.
This is consistent with L. donovani taxon 5661 being absent from the GO/PANTHER
PAINT reference taxon set rather than with an ODC-family placement problem.
