# pucM curation notes

## 2026-08-19

- Q88F14 is strongly assigned as HIU hydrolase by RHEA:23736, EC 3.5.2.17,
  PTHR10395:SF7, and the transthyretin/HIU-hydrolase domain set
  [source: file:PSEPK/pucM/pucM-uniprot.txt "Xref=Rhea:RHEA:23736"] [source: file:PSEPK/pucM/pucM-uniprot.txt "Belongs to the transthyretin family. 5-hydroxyisourate hydrolase subfamily"].
- The existing GO:0006144 process annotation is retained as broad non-core
  context. GO:0019628 is added because HIU hydrolysis is explicitly the second
  reaction of urate oxidation [source: PMID:26349049 "In the second step, HIU is hydrolysed to 2-oxo-4-hydroxy-4-carboxy-5-ureidoimidazoline (OHCU)"].
- The OpenScientist report independently recovers the exact function but states
  that there is `No direct biochemical characterization of Q88F14.` Its
  tetramer, residue-level, and cytoplasmic-location claims are transferred from
  other HIU hydrolases. In particular, its claim that Q88F14 is co-localized
  with a soluble uricase is incompatible with the curated Q88F11/PP_4289
  membrane PuuD route and was not imported.
