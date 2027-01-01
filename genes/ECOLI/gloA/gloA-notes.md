# gloA curation notes (ECOLI)

## 2026-11-11: review for the methylglyoxal detoxification module

- Reviewed as a representative member of `modules/methylglyoxal_detoxification.yaml`.
- No provider deep-research file was generated for this gene in this session; the
  review rests on the cached publications listed in the review, the UniProt record,
  and the PANTHER family files under `interpro/panther/`.
- Literature checked: every PMID cited by the GOA rows (abstracts or full text as cached
  under `publications/`).
- E. coli GloA is the type member of the Ni2+-activated glyoxalase I class (PANTHER
  PTHR46036), distinct from the Zn2+-activated class of human/yeast GLO1 and
  P. aeruginosa GloA3 (PTHR10374:SF30) [PMID:9628737, PMID:10913283].


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `gloA-phylo.yaml` against PANTHER 19.0 (`PTHR46036`, 177 leaves in 53 species; `P0AC81` leaf `PTN000822304` in `PTHR46036:SF5` lies 6 steps below LUCA root `PTN000043163` and 5 steps below Eubacteria branch `PTN000043150` across `HORIZONTAL_TRANSFER` node `PTN008703248` before `[DICDI, DICPU, Gammaproteobacteria]`, retaining all four Ni2+-binding ligands `H5`, `E56`, `H74`, `E122` and catalytic `E122` on `PANTHER:PTHR46036#gloa_ni_ligands` and `#gloa_catalytic_glu`).
- Audited all 3 GOA `IBA` rows (`GO:0004462`, `GO:0005829`, `GO:0051596`), recording `propagation_review` (`NO_FAILURE_CORE`): `UniProtKB:P0AC81` is an expected self-seed (`SUPPORTS_TRANSFER`) on `GO:0004462` and `GO:0005829` alongside characterized plant Ni2+-class GLX1 seeds (`AT1G67280`, `AT1G11840`, `Q948T6`; 53.5–59.1% identity over 127 columns), while *Plasmodium falciparum* `GILP` (`UniProtKB:C6KSP5`, 26.5% identity, replacing `H5`/`E56`/`H74` with `G55`/`K98`/`G116`) is marked `UNRESOLVED` in agreement with `PTHR46036-review.yaml` (`ADD_IKR` / GeneDB query pending full text of [PMID:15843146]).
