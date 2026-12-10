# Manual deep research for LEIDO C8CCV9

Deep-research providers were not available in this runtime on 2026-12-10, so
this file records the manual evidence pass over the fetched UniProt, GOA,
cached publication and PTHR43762 family-review files.

## Gene Identity

- UniProt C8CCV9 is the 502 aa *Leishmania donovani* LdALO protein encoded by
  the experimentally cloned 1509 bp arabinonolactone oxidase gene.
- UniProt places C8CCV9 in PANTHER `PTHR43762:SF1`, the broad ALO1-like branch
  of the aldonolactone oxidase family, and gives it ALO_C plus FAD-binding
  InterPro signatures.
- The UniProt EC and catalytic-activity lines currently predict EC 1.1.3.8
  L-gulonolactone oxidase by ARBA.

## Direct Literature

- PMID:21907739 is the only PMID seeded by `fetch-gene-pmids` for C8CCV9. The
  cached record is abstract-only.
- The abstract reports that recombinant LdALO used D-arabinono-gamma-lactone
  with Michaelis-Menten kinetics but had no detectable activity with the
  mammalian GULO substrate L-gulono-gamma-lactone.
- The same abstract reports that LdALO localized to glycosomes and that LdALO
  overexpression increased parasite survival inside the host.

## Family And PAINT Context

- The reviewed `interpro/panther/PTHR43762/PTHR43762-review.yaml` file scopes
  D-arabinono-1,4-lactone oxidase activity to the PTHR43762:SF1 ALO-like
  branch and records PAINT node `PTN000356435` for `GO:0003885`.
- The same family review leaves L-gulonolactone oxidase activity unresolved for
  SF1 as a whole because the branch also holds decaprenylphosphoryl-ribose
  oxidases and plant L-galactono-1,4-lactone dehydrogenases.
- *L. donovani* is absent from the current PAINT reference-taxon set and has no
  GO-Central IBA rows, so C8CCV9 currently receives InterPro/ARBA-derived
  electronic rows but no PAINT IBA from PTHR43762.

## Curation Implications

- The direct D-arabinono-gamma-lactone assay supports the InterPro2GO
  `GO:0003885` row and conflicts with the UniProtKB-EC-derived `GO:0050105`
  row.
- The `GO:0016491` and `GO:0016899` oxidoreductase rows are true ancestors of
  the exact `GO:0003885` activity but are too general once the direct substrate
  assay is captured.
- FAD binding is consistent with the family/domain architecture but should be
  treated as a non-core cofactor property.
- The direct localization abstract supports the glycosome row. It does not
  resolve a glycosomal membrane location for LdALO, so the generic
  InterPro2GO membrane row is over-annotated.
- The missing PAINT IBA row for `GO:0003885` should be treated as a candidate
  PAINT/GO-Central taxon-scope lead rather than as disagreement with the
  family-level PAINT placement.
