# hmgA (MJ0705, Q58116) - Methanocaldococcus jannaschii HMG-CoA reductase

## Identity check

- Stub `id: Q58116` (HMDH_METJA), gene `hmgA`, ordered locus MJ0705 (also written mj_0705 and
  MJ_0705), NCBITaxon:243232. 405 aa, PE 3 (inferred from homology), Swiss-Prot. Class I
  signatures: InterPro IPR004554 (eukaryotic/archaeal type), CDD cd00643
  HMG-CoA_reductase_classI, NCBIfam TIGR00533 (HMG_CoA_R_NADP). PANTHER PTHR10572:SF24, tree leaf
  PTN000832097.
- `just phylo METJA hmgA` wrote `hmgA-phylo.yaml` for the three IBA rows, all from PAINT node
  PTN000060346. `just paint-losses METJA hmgA` reports no IRD or IKR on the lineage (the tool did
  not use the tree because the PANTHER API now serves release 20 while this repo is pinned to 19.0,
  but `interpro/panther/PTHR10572/PTHR10572-paint.tsv` has no loss rows for this family at all).
- Two genomic neighbours in the PANTHER tree's archaeal clade (PTN000060415) are the HMG-CoA
  reductases of M. acetivorans, T. kodakarensis, H. salinarum, P. aerophilum and S. solfataricus;
  within it MJ0705 sits in the Euryarchaeota node PTN000832096.
- No deep-research provider file (no provider keys in this campaign); this file records the manual
  literature search.

## Literature search (2026-12-19)

Europe PMC queries and outcome:
- `"MJ0705" OR "MJ_0705"` -> 2 hits, both genetic-tool papers that use the gene as a selectable
  marker (PMID:31333590, PMID:35107346).
- `jannaschii AND ("HMG-CoA" OR "hydroxymethylglutaryl" OR mevalonate)` -> 175 hits; nothing with
  enzymology on this protein. Relevant: PMID:16621811 (the modified mevalonate pathway of this
  organism), PMID:30224495, PMID:24375100 (archaeal route variants), PMID:38674651.
- `TITLE:"HMG-CoA reductase" AND (crystal OR structure) AND (archae* OR thermophil*)` ->
  PMID:30702149, the apo and NADPH-bound structures of the HMG-CoA reductase of
  Methanothermococcus thermolithotrophicus, the closest characterised relative of MJ0705.
- Conclusion: **no enzymology has been published on MJ0705 itself.** The evidence for its activity
  is (i) class I family membership with an intact active site, (ii) 79% identity to the structurally
  characterised M. thermolithotrophicus enzyme, and (iii) in vivo statin genetics in the organism.

## What the papers show

- Genetics in the organism itself. M. jannaschii is statin-sensitive
  [source: PMID:31333590 "M. jannaschii was found to be sensitive to mevinolin and simvastatin."], the
  genome has a single copy of this gene
  [source: PMID:31333590 "M. jannaschii genome encodes a single hmgA gene (mj_0705)"], and putting that
  coding region under a strong constitutive promoter makes the organism mevinolin-resistant
  [source: PMID:31333590 "M. jannaschii BM10, but not the wild-type strain, was resistant to mevinolin."].
  Statins are specific inhibitors of HMG-CoA reductase, and resistance by gene dosage is the same
  mechanism as in the H. volcanii mevinolin-resistant mutants (PMID:1556098), so this is in vivo
  evidence that MJ0705 encodes the statin-sensitive HMG-CoA reductase of the cell. The same cassette
  works in a related methanogen
  [source: PMID:35107346 "The M. jannaschii hmgA (MJ0705) gene encoding HMG-CoA reductase was used to confer simvastatin resistance."].
- Closest characterised relative. The methanogen enzyme is class I and binds NADPH
  [source: PMID:30702149 "The structures of the apoenzyme and the NADPH complex are highly similar to those of human HMGR."]; my alignment puts MJ0705 at 79% identity to it over the full length
  (`hmgA-bioinformatics/RESULTS.md`).
- Pathway. M. jannaschii uses the modified mevalonate pathway: it lacks recognisable
  phosphomevalonate kinase and diphosphomevalonate decarboxylase genes and makes isopentenyl
  diphosphate by phosphorylating isopentenyl phosphate
  [source: PMID:16621811 "The MJ0044 gene product was found to phosphorylate isopentenyl phosphate, generating isopentenyl diphosphate."]. Everything upstream of mevalonate 5-phosphate, including
  this reductase and the mevalonate kinase MJ1087 (reviewed as genes/METJA/mvk), is the classical
  chemistry. Which route converts mevalonate 5-phosphate onwards in this organism is unsettled
  (haloarchaeal phosphomevalonate decarboxylase, PMID:24375100, versus the A. pernix dehydratase
  route, PMID:30224495), and does not bear on this gene.

## Class, cofactor, direction

- Class I, by family signature and by the alignment in `hmgA-bioinformatics/`: 46-50% identity to
  the class I enzymes of human, H. volcanii and S. solfataricus against 29-30% to the class II
  enzymes of P. mevalonii and A. fulgidus, with the four class I catalytic residues (human Glu559,
  Lys691, Asp767, His866) aligned to Glu100, Lys235, Asp310 and His400 and the NADP-binding segment
  653-661 of human HMGCR aligned to 193-201 (DAMGMNMVT).
- Cofactor NADPH, **inferred, not measured for this protein**: class I membership, the NCBIfam
  HMG_CoA_R_NADP model, the conserved NADP-binding segment, and the NADPH complex of the
  79%-identical M. thermolithotrophicus enzyme. The review says so explicitly rather than implying
  a measurement. The archaeal counter-example is real: A. fulgidus AF1736 is a class II enzyme with
  dual NAD(H)/NADP(H) specificity (PMID:10892815), so "archaeal" does not fix the cofactor; what
  fixes it here is class I membership, which the alignment establishes.
- Direction: biosynthetic. The organism makes its isoprenoid lipids from mevalonate (PMID:16621811),
  and statin inhibition of this gene's product limits growth (PMID:31333590).
- Localization: catalytic domain only, no membrane anchor, like archaeal HMGRs generally
  [source: PMID:15535874 "the HMGRs of archaea and of certain eubacteria lack a membrane-anchor domain"].
  GOA has no CC row and none is proposed.

## IBA rows (PTHR10572, node PTN000060346)

Same node and same reading as for the S. solfataricus member: the gene is 3 steps below the
Archaea-Eukaryota node across 0 duplications, all seeds sit in the eukaryotic branch (their common
ancestor PTN000060347), and the gene is outside the seed clade but still a descendant of the node.

- GO:0004420: the claim is that the archaeal/eukaryotic ancestor was an NADPH-dependent HMG-CoA
  reductase; MJ0705 retains the class I active site and the organism's statin genetics confirm a
  functional HMG-CoA reductase. ACCEPT.
- GO:0008299: sound but one step general; MODIFY to GO:0019287.
- GO:0016126 sterol biosynthetic process: wrong for this member. Methanogens make no sterols, and a
  UniProt query of the M. jannaschii proteome for squalene monooxygenase (EC 1.14.14.17) and
  lanosterol or cycloartenol synthase (EC 5.4.99.7, EC 5.4.99.41) returns nothing, while the same
  query returns ERG1 and ERG7 for S. cerevisiae and SQLE and LSS for human. REMOVE, with the same
  upstream request as for SACS2/hmgA: an IRD on the archaeal node PTN000060415.

## Decisions

- GO:0004420 IBA + IEA: ACCEPT, core (with the cofactor inference stated).
- GO:0008299 IBA + IEA: MODIFY -> GO:0019287.
- GO:0016126 IBA: REMOVE with the phylo summary quoted and a GO_CENTRAL source defect.
- GO:0015936 IEA: MARK_AS_OVER_ANNOTATED.
- GO:0016616 IEA: TOO_GENERAL.

Note on sibling consistency: the batch-1 review of this organism's mevalonate kinase
(genes/METJA/mvk) accepts its GO:0008299 row on the ground that GO:0019287 "is not a descendant of
GO:0008299". In the current ontology it is, through GO:0019287 is_a GO:0009240 part_of GO:0008299
(checked against QuickGO), which is the closure the action-consistency rules use. That does not make
the mvk decision wrong on the biology - the pathway-level term is true either way - but the
redundancy argument given there does not hold, and this review treats the general term as a
refinable parent instead.

## Gaps

- No enzymology at all on MJ0705: no purified enzyme, no kinetics, no cofactor measurement, no
  structure. Everything rests on homology and on statin genetics.
- Which enzymes carry mevalonate 5-phosphate onward in this organism is unknown (recorded in the
  genes/METJA/mvk review as well).
