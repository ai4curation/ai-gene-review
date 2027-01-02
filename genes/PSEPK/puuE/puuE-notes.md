# puuE (PP_4286, Q88F13) notes

## 2026-12-31 review session

- PP_4286 is the KT2440 PuuE allantoinase. It is 90.3% identical over its full
  308 residues to the characterized Pseudomonas fluorescens PuuE (B5L363)
  (`../allE/allE-bioinformatics/RESULTS.md`), and it matches the PuuE-specific
  NCBIfam TIGR03212 and InterPro IPR017625 entries.
- PuuE was recruited from the polysaccharide deacetylase (NodB) family but acts
  on allantoin [source: PMID:18550550 "The recombinant PuuE protein from Pseudomonas fluorescens exhibits metal-independent allantoinase activity and stereospecificity for the S enantiomer of allantoin"].
  The NodB metal triad is changed in PuuE
  [source: PMID:18550550 "The conserved Asp-His-His metal-binding triad is replaced by Glu-His-Trp, a configuration that is distinctive of PuuE proteins within the protein family"],
  which explains the UniProt caution that the protein lacks residues needed to
  propagate the NodB domain features.
- So the InterPro2GO carbohydrate metabolic process row, which comes from the
  generic NodB/deacetylase signatures, is an over-propagation: PuuE has no
  polysaccharide substrate.
- PP_4286 sits in the PP_4285-PP_4290 purine cluster with pucM, pucL, AllA
  (PP_4288) and the PuuD candidate PP_4289.
- No KT2440-specific assay or mutant was found. The RB-TnSeq nitrogen study
  (PMID:35285712) tested adenine but did not test allantoin; its per-gene values
  are only in a figure and the Fitness Browser is blocked here.
