# Curation Notes: Human `FLII` (`UniProtKB:Q13045`, `PANTHER:PTHR11977:SF51`)

## 1. Modular Architecture & Loss of Ca2+-Activated Actin Severing
- Human `FLII` (`1269 aa`, sequence version 2) pairs an N-terminal 16-LRR domain (`aa 1-400`) with a C-terminal 6-domain gelsolin-like core (`G1-G6`, `aa 491-1256`) lacking a villin headpiece (`VHP`).
- Across all 36 leaves of `PTHR11977:SF51` (`PTN000944520`), `0/36` retain the G1 or G2 Ca2+-coordinating triads: human `FLII` carries `Asp526 / Lys557 / Arg569` at `GSN` `Asp93 / Glu124 / Asp136` in G1 and `Phe646 / Ser668` at `GSN` `Asp214 / Glu236` in G2 (`FLII-phylo.yaml`; `RESULTS.md`).
- Consistent with this active-site divergence, purified mammalian FliI (`PMID:22581781`) and *Drosophila* fliI (`PMID:33033719`) cap actin filament barbed ends (`GO:0051016`) in a Ca2+-independent manner and **do not sever** actin filaments (`GO:0051014` `IBA` -> `REMOVE`), nor is PIP2 binding (`GO:0005546` `IBA` -> `REMOVE`) conserved.

## 2. Dual Cytoskeletal (Sarcomere & Focal Adhesion) and Nuclear Coactivator Roles
- **Sarcomere & pediatric cardiomyopathy**: Biallelic human `FLII` variants cause pediatric dilated cardiomyopathy (`PMID:37561591`), and human `R1245H` knock-in / cardiac deletion shortens cardiac sarcomeric thin filaments via perturbed TMOD1 association (`PMID:37126682`).
- **Nuclear coactivator**: Human `FLII` binds `CARM1`, `GRIP1` (`NCOA2`), and nuclear receptors to coactivate estrogen-receptor target genes (`PMID:14966289`, `NEW` `GO:0003713`), while competing with `FLAP1` (`LRRFIP1`) to restrain beta-catenin/LEF1 transcription (`PMID:16990252`).

## 3. External Provider Audit (`FLII-deep-research-affinage.md`)
- **Critical ortholog-transfer error (`WRONG_STATEMENT`)**: Affinage imported *C. elegans* `Ce-FLI-1` GST-fusion claims from `PMID:10092519` (Ca2+-independent F-actin severing and `Kd = 11 nM` direct Ras binding by the LRR domain) into the human `FLII` mechanistic model, even though both claims were directly tested and refuted for mammalian `FLII` (`PMID:9525888` proved human `FLII` does not associate with Ras or Ras effectors; `PMID:22581781` proved mammalian `FliI` caps barbed ends and does not sever F-actin).
