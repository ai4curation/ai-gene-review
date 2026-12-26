# Identifying PP_3303 among the KAS enzymes of *P. putida*

`identify_paralogs.py` recomputes every identity percentage and residue
correspondence that the PP_3303, fabF and actI-ORF2 reviews quote. Run it with:

```
uv run genes/PSEPK/PP_3303/PP_3303-bioinformatics/identify_paralogs.py
```

Reviewed proteins are read from the repository's own `*-uniprot.txt` flat files.
Comparators are fetched once and cached in the git-ignored `sequences/`. The
*P. putida* F1 proteins have no live UniProtKB entry — A5W712, A5W350 and A5W139
are all deleted as "Not part of a reference proteome" (checked 2026-12-24) — so
they are taken from KEGG under their locus tags and cited by their stable GenBank
protein ids. Alignments are global Biopython `PairwiseAligner`, BLOSUM62, gap
open -11, extend -1, end gaps free.

## Identity against comparators

| query | subject | identities / aligned | identity |
|---|---|---|---|
| PP_3303 (Q88HQ0) | F1 FabF2 (Pput_2422, ABQ78560) | 415/430 | **96.5%** |
| PP_3303 (Q88HQ0) | KT2440 FabF (Q88LL4) | 207/413 | 50.1% |
| PP_3303 (Q88HQ0) | *E. coli* FabF (P0AAI5) | 203/410 | 49.5% |
| PP_3303 (Q88HQ0) | KT2440 FabB (Q88FC3) | 149/402 | 37.1% |
| PP_3303 (Q88HQ0) | F1 FabB (Pput_1693, ABQ77849) | 149/402 | 37.1% |
| KT2440 FabF (Q88LL4) | F1 FabF1 (Pput_3798, ABQ79922) | 411/414 | **99.3%** |
| KT2440 FabF (Q88LL4) | *E. coli* FabF (P0AAI5) | 278/412 | 67.5% |
| KT2440 FabB (Q88FC3) | F1 FabB (Pput_1693, ABQ77849) | 404/406 | **99.5%** |

Operon context, KT2440 PP_3300–PP_3302 against the F1 *fabF2* cluster:

| KT2440 | F1 | identities / aligned | identity |
|---|---|---|---|
| PP_3300 (TetR regulator) | Pput_2425 | 183/204 | 89.7% |
| PP_3301 (efflux MFP subunit) | Pput_2424 | 351/367 | 95.6% |
| PP_3302 (RND efflux transporter) | Pput_2423 | 1013/1030 | 98.3% |

So PP_3303 is the counterpart of F1 FabF2, not of either FabF, and its whole
genomic neighbourhood corresponds to the F1 *fabF2* cluster.

## Catalytic triad

Anchored on actI-ORF1, whose three positions UniProt annotates as active sites:

| actI-ORF1 | actI-ORF2 | *E. coli* FabF |
|---|---|---|
| C212 | **Q161** | C164 |
| H352 | **D297** | H304 |
| H389 | **R332** | H341 |

Anchored on *E. coli* FabF instead:

| protein | C164 | H304 | H341 |
|---|---|---|---|
| PP_3303 (Q88HQ0) | C184 | H325 | H361 |
| KT2440 FabF (Q88LL4) | C164 | H304 | H341 |
| actI-ORF1 (Q02059) | C212 | H352 | H389 |
| actI-ORF2 (Q02062) | **Q161** | **D297** | **R332** |

The two anchorings agree, so the actI-ORF2 substitutions do not depend on which
protein is used as reference. Context motifs read straight off Q02062:

- Q161 `ALVAE·Q·AGGLD` — the conserved glutamine of chain-length factors
- D297 `DVVFA·D·GAGVP`
- R332 `KTTTG·R·LYSGG`
- S145 `NTGQI·S·IRHGM` — Ser at position 145 of Q02062 itself, which is why
  PMID:10684659's residue numbering cannot be mapped onto this sequence by a
  single offset (see that reference's `reference_review` in the actI-ORF2 review)

## Correction this script produced

An earlier hand-run of the same alignments recorded "210/420 = 50.0%" for
PP_3303 against KT2440 FabF in the PP_3303 notes. That figure is really PP_3303
against **F1 FabF1** (Pput_3798); the KT2440 FabF comparison is 207/413 = 50.1%.
Both are about 50%, so no conclusion changes, but the notes attributed the
number to the wrong pair and have been corrected.
