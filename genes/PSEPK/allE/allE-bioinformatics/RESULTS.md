# allE (PP_3530, Q88H35) bioinformatics

## Pairwise identity

Script: `pairwise_identity.py` (Biopython global alignment, BLOSUM62, gap open -10,
extend -0.5; sequences fetched live from UniProt). Run on 2026-12-31 with:

```
uv run python genes/PSEPK/allE/allE-bioinformatics/pairwise_identity.py \
  Q88H35:P75713 Q88H35:Q8GXV5 Q88F13:B5L363 P59285:P77731
```

| query | subject | len_q | len_s | identical | aligned cols | % id (shorter) |
|---|---|---|---|---|---|---|
| Q88H35 (PP_3530) | P75713 (E. coli AllE/UGHY) | 278 | 261 | 80 | 256 | 30.7 |
| Q88H35 (PP_3530) | Q8GXV5 (A. thaliana UGLYAH) | 278 | 298 | 82 | 258 | 29.5 |
| Q88F13 (PP_4286 PuuE) | B5L363 (P. fluorescens PuuE) | 308 | 308 | 278 | 308 | 90.3 |
| P59285 (PP_4288 AllA) | P77731 (E. coli AllA) | 167 | 160 | 82 | 160 | 51.2 |

PP_3530 is only about 31% identical to E. coli AllE, the characterized
(S)-ureidoglycine aminohydrolase, and to the Arabidopsis enzyme.
KT2440 PuuE is 90.3% identical to the characterized P. fluorescens PuuE, and
KT2440 AllA is 51.2% identical to the characterized E. coli AllA.

## Family and context checks (UniProt and InterPro API, 2026-12-31)

Script: `family_context_checks.py` (live UniProt REST queries over the KT2440
proteome, organism_id 160488). Run on 2026-12-31 with
`uv run python genes/PSEPK/allE/allE-bioinformatics/family_context_checks.py`.
It prints, for each model, the KT2440 proteins carrying it, with positive controls
(NF040771, IPR017625, IPR007247) next to the absence checks:

| model | role | KT2440 hits |
|---|---|---|
| NF040771 | UGLYAH2 allantoicase | Q88H35 (PP_3530) |
| TIGR03214 | ura-cupin family | Q88H35 (PP_3530) |
| TIGR03176 | AllC allantoate deiminase | none |
| NF006768 | allC allantoate deiminase | none |
| NF006769 | PRK09290 allantoate amidohydrolase, broad | Q88FQ3 (PP_4034), Q88Q81 (PP_0614) |
| IPR005164 | classical allantoicase | none |
| IPR017593 | AllB-type allantoinase | none |
| IPR017625 | PuuE allantoinase | Q88F13 (PP_4286) |
| IPR007247 | ureidoglycolate lyase | P59285 (PP_4288) |

The same script prints the NCBIfam and PANTHER cross-references of E. coli AllE
(P75713) and AllC (P77425) and the PP_3526-PP_3534 neighbourhood. Points drawn
from that output:

- Q88H35 matches NCBIfam NF040771, named "bifunctional allantoicase/(S)-ureidoglycine
  aminohydrolase, UGLYAH2 family", as well as the broader TIGR03214 ura-cupin model.
  E. coli AllE (P75713) matches TIGR03214 but not NF040771.
- No KT2440 protein matches the AllC-specific allantoate deiminase models TIGR03176
  or NF006768, which E. coli AllC (P77425) matches. PP_4034 (Q88FQ3) and PP_0614
  (Q88Q81) share PANTHER PTHR32494:SF5 with E. coli AllC and match the broad
  PRK09290-derived models NF006769/NF006771, so an AAH-like activity in KT2440 is
  not fully excluded.
- Genomic neighbourhood: PP_3530 is not in a purine-catabolism cluster. Its
  neighbours are PP_3528 (SsuA-like sulfonate-binding protein), PP_3529 (dmoA-II
  dimethyl-sulfide monooxygenase) and PP_3531 (START-domain protein). PuuE (PP_4286)
  and AllA (PP_4288) instead sit together in the PP_4285-PP_4290 purine cluster.
