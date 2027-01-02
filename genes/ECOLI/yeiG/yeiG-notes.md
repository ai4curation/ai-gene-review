# yeiG (E. coli K-12) review notes

2026-11-11. Reviewed as an exemplar for the glutathione-dependent formaldehyde
detoxification module.

- Deep research: no deep-research provider credentials were available in this
  session, so no deep-research file was generated. The review rests on
  PMID:16567800 (abstract-only in cache) and the curated UniProt record.
- FrmB and YeiG share S-formylglutathione as best substrate [source: PMID:16567800 "both proteins had the highest hydrolytic activity toward S-formylglutathione"].
- Only the double deletion is formaldehyde sensitive [source: PMID:16567800 "The simultaneous deletion of both frmB and yeiG genes was required to increase the sensitivity of the growth of E. coli cells to formaldehyde"].
- formaldehyde metabolic process (GO:0046292) rows MODIFY to the catabolic child GO:0046294.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `yeiG-phylo.yaml` against PANTHER 19.0 (`PTHR10061`, 124 leaves in 100 species and 3 subfamilies; `P33018` leaf `PTN000006938` in `PTHR10061:SF1` lies 7 steps below LUCA root `PTN000006872` across `HORIZONTAL_TRANSFER` node `PTN007418738` before `[Eukaryota, Proteobacteria]` and proteobacterial duplication `PTN000006936` splitting constitutive `YeiG` from inducible paralog `FrmB`/`P51025`).
- Audited both GOA `IBA` rows (`GO:0005829`, `GO:0018738`), recording `propagation_review` (`NO_FAILURE_CORE`, aligned with `PTHR10061-review.yaml` `SOUND` assessments; self-seed `UniProtKB:P33018` on `GO:0018738` marked `SUPPORTS_TRANSFER`), added verbatim `yeiG-phylo.yaml` quotes, and replaced uncited `yeiG-notes.md` in `references`.
