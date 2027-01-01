# PP_3303 curation notes

- UniProt accession Q88HQ0 has the diagnostic KAS-II InterPro assignment
  [source: file:PSEPK/PP_3303/PP_3303-uniprot.txt "InterPro; IPR017568; 3-oxoacyl-ACP_synth-2."].
- The exact 3-oxoacyl-ACP synthase activity and broad fatty-acid biosynthetic
  process are accepted from convergent family/rule evidence.
- This first pass does not treat PP_3303 as equivalent to FabF. The target's
  preferred chain length, conditional use, and possible specialized branch
  remain unresolved.
- Generic acyltransferase parents are replaced by the specific KAS term.

## Re-review, December 2026

The first pass treated PP_3303 as an unidentified KAS-II paralog whose substrate
range was unresolved. It is identifiable: it is the counterpart of the *P. putida*
F1 protein FabF2, characterised in [PMID:34181948].

Alignments (Biopython PairwiseAligner, BLOSUM62, gap -11/-1, global):

| pair | identity |
|---|---|
| Q88HQ0 vs Pput_2422 (F1 FabF2) | 415/430 = 96.5% |
| Q88HQ0 vs Q88LL4 (KT2440 FabF) | 207/413 = 50.1% |
| Q88HQ0 vs P0AAI5 (*E. coli* FabF) | 203/410 = 49.5% |
| Q88HQ0 vs Q88FC3 (KT2440 FabB) | 149/402 = 37.1% |

The genomic context corresponds as well. [PMID:34181948] describes the F1 operon as
a TetR repressor first and *fabF2* last, with "the two intervening genes encode an
unrelated efflux pump"; KT2440 PP_3300–PP_3303 is the same arrangement, and the
proteins match: PP_3300/Pput_2425 89.7%, PP_3301/Pput_2424 95.6%, PP_3302/Pput_2423
98.3%.

All of these numbers are recomputed by
`PP_3303-bioinformatics/identify_paralogs.py`, with the output and method in
that folder's `RESULTS.md`. Writing that script corrected one figure in the
table above: "210/420 = 50.0%" was really PP_3303 against *F1* FabF1, not
against KT2440 FabF, which is 207/413 = 50.1%. Both are about 50% and no
conclusion changes, but the number had been attributed to the wrong pair.

What the paper establishes for that protein:

- It is FabB-like, not FabF-like: "These data indicate that P. putida F1 FabB and
  FabF2 both have the activity of E. coli FabB, whereas FabF1 has the activity of
  E. coli FabF." [PMID:34181948]
- It is poor at the FabF reaction: "Hence, in the native host, FabF2 has only a weak
  ability to convert of C16:1-ACP to C18:1-ACP." [PMID:34181948]
- It is cryptic, held off by the operon's repressor: "Pput_2425 controls expression
  of itself, the fabF2 gene cluster, and thus fabF2 expression" [PMID:34181948]

This reverses the deep-research file's central claim, which transferred the *E. coli*
FabF role (cis-vaccenate synthesis, thermal regulation, solvent-tolerance precursor
supply) to PP_3303. That file reaches its conclusions without citing [PMID:34181948]
at all, and its `reference_review` is now MISCITED. Its genomic-context observation
is correct and is the one claim cited from it.

Annotation changes: GO:0004315 and GO:0006633 keep ACCEPT but now rest on the F1
genetics rather than on family labels; cytosol moved ACCEPT to KEEP_AS_NON_CORE to
match the KT2440 *fabB* and *fabF* reviews, and was dropped from
`core_functions.locations`; the stale GO:0016747 GO_REF:0000120 row was replaced by
the GO_REF:0000002 row now in GOA. No unsaturated-fatty-acid process term is
asserted: the capability is shown for the F1 counterpart on derepression, not for
this protein in this strain.

### Review round 2

- `GO:0016746` and `GO:0016747` relabelled from `MARK_AS_OVER_ANNOTATED` to
  `TOO_GENERAL`, for the reason given in the fabF notes: the rows' own reasons state
  the `TOO_GENERAL` case, and `GO:0004315`, accepted here, is a descendant of both.
- Added `PP_3303-bioinformatics/` so the identity figures are reproducible.
