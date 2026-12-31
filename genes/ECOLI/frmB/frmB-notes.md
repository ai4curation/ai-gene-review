# frmB (E. coli K-12) review notes

2026-11-11. Reviewed as an exemplar for the glutathione-dependent formaldehyde
detoxification module.

- Deep research: no deep-research provider credentials were available in this
  session, so no deep-research file was generated. The review rests on
  PMID:16567800 (abstract-only in cache) and the curated UniProt record.
- FrmB and YeiG share S-formylglutathione as best substrate [source: PMID:16567800 "both proteins had the highest hydrolytic activity toward S-formylglutathione"].
- Only the double deletion is formaldehyde sensitive [source: PMID:16567800 "The simultaneous deletion of both frmB and yeiG genes was required to increase the sensitivity of the growth of E. coli cells to formaldehyde"].
- formaldehyde metabolic process (GO:0046292) rows MODIFY to the catabolic child GO:0046294.

## 2026-12-22 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `frmB-phylo.yaml` (`PANTHER:PTHR10061`, 124 leaves across 100 species; `frmB` / `UniProtKB:P51025` at leaf `PTN000006937` in `PTHR10061:SF0`, 6 steps below LUCA family root `PTN000006872` across horizontal transfer `PTN007418738` and proteobacterial duplication `PTN000006936` separating `SF0` from `SF1`, path length 1.549).
- Unshared YAML `supported_by` anchor onto the sibling `IDA` row and added structured `propagation_review` (`NO_FAILURE_CORE`) plus verbatim `frmB-phylo.yaml` and `PTHR10061-review.yaml` quotes on both GOA `IBA` rows:
  - `GO:0005829` (`cytosol`, `PTN000006872`, 2 opisthokont xenolog seeds in `PTN000006875`: human `UniProtKB:P10768` `ESD` at 49% identity and yeast `SGD:S000003604` `YJL068C` at 44% identity over 273 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`; `SOUND` across leaderless soluble `SF0`/`SF1` members in `PTHR10061-review.yaml`).
  - `GO:0018738` (`S-formylglutathione hydrolase activity`, `PTN000006872`, 4 seeds in `PTN007418738`: self `UniProtKB:P51025`, *E. coli* `SF1` paralog `UniProtKB:P33018` `yeiG` at 53% identity, *Arabidopsis* `AGI_LocusCode:AT2G41530` at 53% identity, and yeast `SGD:S000003604` at 44% identity): `ACCEPT` (`NO_FAILURE_CORE`).
