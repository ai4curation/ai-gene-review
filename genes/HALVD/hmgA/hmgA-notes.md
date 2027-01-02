# hmgA (HVO_2583, Q59468) - Haloferax volcanii HMG-CoA reductase

## Identity check

- Stub `id: Q59468` (HMDH_HALVD), gene `hmgA` (synonyms hmg, hmgR, the "mev" mevinolin-resistance
  determinant), ordered locus HVO_2583, NCBITaxon:309800. 403 aa, PE 1, Swiss-Prot.
- Class I HMG-CoA reductase signatures: InterPro IPR004554 (eukaryotic/archaeal type), CDD
  cd00643 (HMG-CoA_reductase_classI), NCBIfam TIGR00533 (HMG_CoA_R_NADP). PANTHER
  PTHR10572:SF24. H. volcanii is not a PANTHER 19 reference genome: GOA's TreeGrafter rows graft
  it onto PTN000832098, the H. salinarum VNG_1875G leaf of the six-member Archaea clade
  (PTN000060415) of PTHR10572. No IBA rows, so `just phylo` wrote nothing.
- No deep-research provider file (no provider keys in this campaign); this file records the
  manual literature search.

## Literature search (2026-12-19)

Europe PMC queries and outcome:
- `(HVO_2583 OR "HMG-CoA reductase" OR "hydroxymethylglutaryl") AND (Haloferax OR "Halobacterium
  volcanii")` -> 86 hits. Primary papers on this protein: PMID:1556098 (gene, mevinolin
  resistance), PMID:8550415 (purification, kinetics), PMID:9007988 (His398 mutagenesis),
  PMID:16969709 (salinity regulation); marker papers PMID:11283291 (H. hispanica homolog).
  The rest are reviews, biotechnology or other organisms.
- `AUTH:"Rodwell VW" AND (archae* OR Haloferax OR Sulfolobus)` -> class I/II background
  (PMID:10068515, PMID:15535874, PMID:10892815) and S. solfataricus papers.
- `TITLE:"HMG-CoA reductase" AND (crystal OR structure) AND (archae* OR ...)` -> PMID:30702149
  (Methanothermococcus thermolithotrophicus HMGR structure with NADPH). No H. volcanii structure.
- Full texts of PMID:8550415, PMID:9007988 and PMID:1556098 are not retrievable here (PMC and
  Europe PMC refused); claims below rest on abstracts and on the curated UniProt lines that cite
  them with ECO:0000269.

## What the papers show

- Gene and genetic evidence. Spontaneous mevinolin-resistant mutants amplify the gene or carry a
  promoter point mutation, both raising enzyme level [source: PMID:1556098 "Sequence analysis shows that this resistance determinant encodes an HMG-CoA reductase very like its eukaryotic homologs"].
  The same abstract contrasts the domains [source: PMID:1556098 "Both eukaryotes and archaebacteria use 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase to synthesize mevalonate, which eukaryotes employ in the production of sterols and archaebacteria need for the isoprenoid side chains of their unique and characteristic lipids."].
- Biochemistry. Recombinant enzyme, activated by 3 M KCl, purified to homogeneity
  [source: PMID:8550415 "Kms were 66 microM (NADPH) and 60 microM [(S)-HMG-CoA]."]; competitive
  inhibition by (R)-HMG-CoA and lovastatin; it also catalyses mevaldehyde reduction and
  oxidative acylation of mevaldehyde, the partial reactions of class I HMGR
  [source: PMID:8550415 "These properties are comparable to those of hamster and P. mevalonii HMG-CoA reductases, suggesting a similar catalytic mechanism."]. UniProt: Km 46 uM (S)-HMG-CoA,
  66 uM NADPH, pH optimum 7.3 (ECO:0000269 to PMID:8550415).
- Active site. H398Q loses HMG-CoA reduction but keeps mevaldehyde reduction
  [source: PMID:9007988 "By analogy to hamster HMG-CoA reductase, we conclude that His 398 is the active site histidine."].
- Regulation. More protein and transcript at high salinity
  [source: PMID:16969709 "Enzymatic assays confirmed that HMGR activity is more abundant in cells grown at high salinity."].

## Class, cofactor, direction

- Class I (TIGR00533, cd00643, IPR004554; eukaryote-like by sequence, PMID:1556098).
- Cofactor NADPH, measured (Km 66 uM). The abstract does not report an NADH test. GO:0004420
  (NADPH) is the right MF; GO:0140643 (NADH, EC 1.1.1.88) does not apply.
- Direction: biosynthetic, HMG-CoA -> mevalonate (reductive deacylation measured; the oxidative
  acylation of mevaldehyde is a partial reaction measured in vitro, not a catabolic role). The
  organism makes its isoprenoid lipids through the mevalonate pathway (PMD + IPK route,
  PMID:24375100), so this enzyme supplies mevalonate for isopentenyl diphosphate.
- Localization: 403-residue catalytic domain only, no membrane anchor
  [source: PMID:15535874 "the HMGRs of archaea and of certain eubacteria lack a membrane-anchor domain"].
  No CC row exists in GOA; I did not add one (soluble cytoplasmic enzyme by sequence, no
  direct localisation assay).

## Decisions

- GO:0004420 IEA: ACCEPT, core (measured NADPH-dependent HMG-CoA reduction).
- GO:0008299 IEA (IPR004554 + TreeGrafter): MODIFY -> GO:0019287. The row's own evidence is a
  class I HMG-CoA reductase signature; the mevalonate it makes enters isopentenyl diphosphate
  synthesis, and GO:0019287 is carried by class I HMGR comparators (A. thaliana HMG1 IDA,
  S. pombe hmg1 IMP; QuickGO query by term id, checked to return positives).
- GO:0016126 sterol biosynthesis IEA (TreeGrafter, PTN000832098, inherited from the
  Archaea-Eukaryota IBD at PTN000060346): REMOVE. Archaea make no sterols; PMID:1556098
  contrasts sterols (eukaryotes) with archaeal isoprenoid lipid chains. The PAINT seeds for
  this term are all eukaryotic (see the SACS2/METJA hmgA phylo extracts).
- GO:0015936 coenzyme A metabolic process IEA: MARK_AS_OVER_ANNOTATED (CoA is a released
  product, not a CoA-pathway role), as in yeast HMG1, human HMGCR and the other HMGR reviews.
- GO:0016616 IEA (IPR009029, a class I/II substrate-binding superfamily): TOO_GENERAL. The
  signature cannot choose NADPH vs NADH, so MODIFY is not supported by the row's evidence; the
  accepted GO:0004420 entails it.

## Gaps

- No structure of the H. volcanii enzyme; salt-dependent activation (3 M KCl) and the
  paradoxical salinity response (more HMGR, less lipid and carotenoid at high salt;
  PMID:16969709) are unexplained.
- GOA carries no experimental row for this protein even though it was purified and assayed
  (curation gap, not a knowledge gap).
