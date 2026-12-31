# FRDA manual deep-research fallback

## Retrieval

- `just fetch-gene LEIDO FRDA` did not resolve the symbol alone because UniProtKB
  records the locus as `LDBPK_251090`. I seeded the review with
  `I7HD01` using `ai-gene-review fetch-gene LEIDO FRDA --uniprot-id I7HD01
  --alias FRDA`.
- `just deep-research-falcon LEIDO FRDA --fallback perplexity-lite` failed before
  producing provider output because Falcon and the Perplexity fallback both
  reported no usable external provider. This manual fallback records the
  literature and PANTHER synthesis instead of creating a provider-labeled file.
- The seeded review cited one L. donovani primary paper, PMID:26032732. A PubMed
  search for `(Leishmania donovani frataxin) OR Ld-frataxin OR LDBPK_251090`
  returned only PMID:26032732, so this pass found no second L. donovani
  publication that directly characterizes FRDA.

## Evidence synthesis

- Zaidi et al. 2015 cloned, purified and assayed L. donovani frataxin. The local
  PMID:26032732 cache is abstract-only, but the abstract supports direct Ld-IscU
  binding, stimulation of Ld-IscS cysteine-desulfurase activity in the presence
  of LdIscU and iron, and mitochondrial localization by digitonin fractionation
  and indirect immunofluorescence.
- The same abstract supports an iron-carrier role for Fe-S cluster biogenesis,
  but it does not report ferroxidase assays, ferric-specific binding, or binding
  of a preformed [2Fe-2S] cluster by Ld-frataxin. Existing ferroxidase rows are
  inherited by InterPro/EC or human ISS and are marked as over-annotated pending
  L. donovani enzymology or clear evidence that frataxin ferroxidase activity is
  an evolved physiological activity rather than an assembled-frataxin in vitro
  capability.
- The PANTHER `GO:0051537` [2Fe-2S] cluster-binding IBD in `PTHR16821` is seeded
  only by human FXN. The accessible Yoon and Cowan 2003 abstract describes
  human holofrataxin mediating iron delivery for [2Fe-2S] cluster formation on
  ISU; it does not show that frataxin itself binds the assembled cluster. The
  L. donovani TreeGrafter row is therefore left unresolved rather than removed.
- PTHR16821 has PAINT IBD rows for `GO:0005739`, `GO:0008198`, `GO:0008199`,
  `GO:0034986`, and `GO:0051537` at `PTN000423706`, and for `GO:0016226` at
  `PTN004495696`; `I7HD01` is a PTHR16821/PTHR16821:SF2 member but the seeded
  L. donovani GOA snapshot has no GO-Central IBA rows because taxon 5661 is
  absent from the current PAINT reference-taxon set. The supported terms among
  those IBDs are therefore a candidate PAINT/GOA coverage request, while
  `GO:0008199` and `GO:0051537` should wait for the underlying ferric-binding
  and cluster-binding evidence to be clarified.
