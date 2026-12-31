# mutL (Q9HUL8, P. aeruginosa PAO1) notes

- P. aeruginosa lacks Dam and MutH [source: PMID:15709980 "Although Pseudomonas aeruginosa does not have the corresponding E. coli MutH and Dam homologues"].
- Purified PaMutL is a metal-dependent endonuclease that nicks closed duplex plasmids without sequence specificity
  [source: PMID:23969026 "PaMutL was able to nick covalently closed circular plasmids"]
  [source: PMID:21889424 "Pseudomonas aeruginosa MutL protein possess an in vitro metal ion-dependent endonuclease activity."].
  Added as NEW IDA GO:1990238 double-stranded DNA endonuclease activity.
- The UniProt HAMAP function text ("dam-dependent methyl-directed") is wrong for this organism; recorded as a source defect.
- Decisions on mismatched DNA binding (REMOVE), DNA damage sensor (REMOVE), ATP binding (KEEP_AS_NON_CORE)
  and broad processes (TOO_GENERAL) match the PSEPK and B. subtilis MutL reviews.
- No deep-research file was generated for this gene.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `mutL-phylo.yaml` (`PTHR10073:SF12`, leaf `PTN002225929`, 633 aa).
- Audited all 3 GOA `IBA` rows and aligned `propagation_review` with `interpro/panther/PTHR10073/PTHR10073-review.yaml`:
  - `GO:0006298` (`mismatch repair`, `PTN000008161`, LUCA root, 4 steps, path length 1.529): `ACCEPT` (`NO_FAILURE_CORE`), nearest seed 1:1 Gammaproteobacteria ortholog *E. coli* `MutL` (`UniProtKB:P23367`, `PTN000008429`, 52.8% identity over 394 aligned columns); deuterostome `PMS1` seed `MGI:MGI:1202302` marked `UNRESOLVED` per proposed `ADD_IRD` at `PTN000008324`.
  - `GO:0016887` (`ATP hydrolysis activity`, `PTN000008416`, Eubacteria speciation node, 3 steps, path length 1.12): `ACCEPT` (`NO_FAILURE_CORE`), sole seed *E. coli* `MutL` (`UniProtKB:P23367`, 52.8% identity).
  - `GO:0032300` (`mismatch repair complex`, `PTN000008161`, LUCA root, 4 steps): `ACCEPT` (`NO_FAILURE_CORE`), seeded by 11 eukaryotic MutL homologs in `PTN000008319` (nearest human `MLH1` `UniProtKB:P40692`, 24.0% identity over 579 columns), assessed `SOUND` at the root.
- Verified `PANTHER:PTHR10073#endonuclease_motif` on anchor `Q9HUL8` (`D467`, `H469`, `E473`, `E478` retained) and quoted on `NEW` `IDA` `GO:1990238`.
