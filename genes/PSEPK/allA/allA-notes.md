# allA (PP_4288, P59285) notes

## 2026-12-31 review session

- P59285 is a Swiss-Prot entry whose function, Ni2+ cofactor and pathway come
  from the HAMAP rule MF_00616. The only KT2440-specific experimental data are
  a structural-genomics crystal structure (PDB 2BDR, Northeast Structural
  Genomics target Ppr49) that supports a homodimer.
- KT2440 AllA is 51.2% identical to E. coli AllA (P77731)
  (`../allE/allE-bioinformatics/RESULTS.md`).
- The reaction: E. coli AllA releases urea, not ammonia, from ureidoglycolate
  [source: PMID:24107613 "Therefore, consistent with EC 4.3.2.3, AllA catalyses release of urea from ureidoglycolate"],
  and needs nickel
  [source: PMID:24107613 "indicating that AllA, like urease, is a nickel-dependent enzyme"].
  So the GOA ureidoglycolate lyase row is the right reaction, and the older
  "ureidoglycolate hydrolase" name (in the PDB title) is the deprecated one.
- PP_4288 sits in the PP_4285-PP_4290 purine cluster beside puuE (PP_4286).
- No KT2440 assay or mutant on allantoin was found. The RB-TnSeq nitrogen study
  (PMID:35285712) tested adenine, not allantoin.
