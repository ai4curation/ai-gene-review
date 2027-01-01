# NaBBL2_candidate_FOX1_2 Notes

- The full preprint makes **BBLa/NicGS** a mechanistically defined late-pathway enzyme that drives stereoselective nicotine formation, with both structural and dropout support. [source: file:projects/NICOTINE_BIOSYNTHESIS/biorxiv-nicotine-glucosylation-notes.md "BBLa = NicGS, an (S)-nicotine glucoside synthase that drives pathway stereoselectivity"] [source: file:projects/NICOTINE_BIOSYNTHESIS/biorxiv-nicotine-glucosylation-notes.md "removing BBL/NicGS reduces nicotine and leaves residual racemic product"]
- That strengthens the existing choice to keep **FOX1_2** as the best current BBL2-like anchor, while still leaving exact NICAT BBL paralog resolution open. [source: file:projects/NICOTINE_BIOSYNTHESIS/biorxiv-nicotine-glucosylation-notes.md "For the NICAT project, this paper is therefore strongest for pathway-role assignment and weakest for exact paralog/accession resolution."]

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: project mapping currently treats NaBBL2_candidate_FOX1_2 as the best NICAT anchor for the BBL/NicGS late nicotine-pathway oxidoreductase role.

## Re-review 2026-12-22 (second look, no history record existed)

- UniProt and GOA were re-fetched. The entry is live, the sequence is unchanged, and
  no GOA row was added or withdrawn since the first review; only the annotation dates
  and some cross-references moved, and the `DR GO; GO:0009820 alkaloid metabolic
  process` keyword line was dropped by UniProt (it was never a GOA row here).
- The "NaBBL candidate" framing does not survive a sequence check. A reproducible
  comparison against the six curated *Nicotiana tabacum* BBLs puts FOX1_2 at
  37.8-40.0% identity to all of them, and its nearest characterised relative is
  62.5% to AtBBE-like 15 (O64743). The method reproduces the 92.8% NtBBLa/NtBBLb figure published in
  PMID:42151135, so the numbers are on the same scale as the paper's.
  [source: file:NICAT/NaBBL2_candidate_FOX1_2/NaBBL2_candidate_FOX1_2-bioinformatics/RESULTS.md "None of the five reviewed accessions is an ortholog of a characterised nicotine-pathway BBL."]
- The *N. attenuata* orthologs of the nicotine BBLs are A0A1J6IV92 (A4A49_00769,
  93.1% to NtBBLa) and A0A1J6IW50 (FOX1_1, 88.7%), neither of which is reviewed here.
  [source: file:NICAT/NaBBL2_candidate_FOX1_2/NaBBL2_candidate_FOX1_2-bioinformatics/RESULTS.md "the *N. attenuata* orthologs of the characterised nicotine BBLs are **A0A1J6IV92**"]
- Consequences recorded in the review: `GO:0042179` nicotine biosynthetic process is
  REMOVEd with a `WRONG_GENE_PRODUCT` query to UniProt against the ARBA/UniPathway
  propagation; `GO:0005773` vacuole becomes MARK_AS_OVER_ANNOTATED, because the
  vacuolar evidence in this family is Kajikawa et al. 2011 on the tobacco BBLs;
  `GO:0016491` oxidoreductase activity becomes ACCEPT (the earlier
  MARK_AS_OVER_ANNOTATED rested on the family's nicotine role); and the earlier
  REMOVE of `GO:0071949` as "a redundant duplicate" is withdrawn, since
  `GO:0071949` is the *child* of `GO:0050660` and REMOVE is not a way to deduplicate
  rows supporting one claim.
- The provider deep-research file was read and adjudicated in the review's
  `reference_review` rather than edited: it argues from the entry's own propagated
  statements, so it cannot test them.
- Family-level findings are in `interpro/panther/PTHR32448/PTHR32448-review.yaml`,
  created in the same pass.
