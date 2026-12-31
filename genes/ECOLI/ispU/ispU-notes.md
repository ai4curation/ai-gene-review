# ispU (UppS, P60472) curation notes

- Deep research: no provider deep-research file was generated for this gene in this
  session (no provider API keys available in the container); the review is based on the
  Swiss-Prot record and the cached publications listed below. No provider-named file was
  written manually.
- Literature checked (cached abstracts): PMID:9882662 (purification from soluble
  fraction, identification as YaeS), PMID:10217761 (rth essential; ts mutants lose
  C55-P and lyse), PMID:10978182 (kinetics, C55 product), PMID:11581264 and
  PMID:12756244 (structures; Leu-137 chain-length control, Mg2+ site), PMID:18304323
  (cytosol proteome; supplementary data not cached).
- Core: GO:0008834 + GO:0016094, cytosol
  [source: PMID:10978182 "to generate C(55) undecaprenyl pyrophosphate."].
- Parent MF terms (GO:0004659, GO:0016765, GO:0045547) are TOO_GENERAL because
  GO:0008834 is accepted. DisProt "small molecule binding" rows restate substrate
  binding during catalysis and are TOO_GENERAL.
- PAINT: PTN000033434 (proteobacterial UppS clade, GO:0008834/GO:0000287/GO:0005829)
  and PTN000033324 (PTHR10291 root; GO:0045547, GO:0016094). P60472 is the reference
  protein of the PTHR10291 family review.
- Review round (PR #5923): Mg2+ rows now separate catalytic Mg2+ dependence [source: PMID:9882662 "All enzymes were absolutely Triton X-100 and MgCl2 dependent."] from the structural His-199/Glu-213 site [source: PMID:12756244 "possibly plays a structural rather than catalytic role"].


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)
- Generated `ispU-phylo.yaml`: `ECOLI/ispU` (`PTN000033441`, `PTHR10291:SF0`, 253 aa) sits 6 steps below family-root `PTN000033324` (`SPECIATION` at `LUCA`, 380 leaves in 139 species across 27 subfamilies) across 1 duplication (`PTN008497216`, path length 1.479) and 3 speciation steps below `PTN000033434` (`SPECIATION` at `Proteobacteria`, 14 leaves, 0 duplications, path length 0.585). All 5 IBD rows are assessed `SOUND` in `PTHR10291-review.yaml`.
- `GO:0000287` (`magnesium ion binding`), `GO:0005829` (`cytosol`), and `GO:0008834` (`ditrans,polycis-undecaprenyl-diphosphate synthase [(2E,6E)-farnesyl-diphosphate specific] activity`) at `PTN000033434`: all `ACCEPT` / `NO_FAILURE_CORE`, seeded by `UniProtKB:P60472` (`SELF`).
- `GO:0016094` (`polyprenol biosynthetic process`, `ACCEPT` / `NO_FAILURE_CORE` at `PTN000033324`): 3/3 seeds resolved (`UniProtKB:P60472` `SELF`, 1:1 bacterial ortholog `UniProtKB:P9WFF7` `MYCTU Rv2361c` at 42% identity over 227 cols / 90% target coverage, and bacterial paralog `UniProtKB:P9WFF5` `MYCTU Rv1086` at 34% identity over 219 cols).
- `GO:0045547` (`ditrans,polycis-polyprenyl diphosphate synthase [(2E,6E)-farnesyl diphosphate specific] activity`, `TOO_GENERAL` / `TERM_SCOPING_PROBLEM` with `GRANULARITY_MISMATCH` + `COMPARTMENT_OR_COMPLEX_MISMATCH` at `PTN000033324`): 4/4 Opisthokont seeds resolved (`PomBase:SPAC4D7.04c` 32%, `UniProtKB:Q86SQ9` 36%, `SGD:S000000206` 35%, `SGD:S000004707` 31%, `ispU` outside `PTN000033329`); parent reaction class is entailed by `GO:0008834` and the `contributes_to` qualifier comes from heteromeric eukaryotic DHDDS/NUS1 complexes whereas bacterial IspU is an active homodimer.

## 2026-12-31 audit of rejected rows

GO:0036094 small molecule binding (DisProt, two rows): over-annotated -> TOO_GENERAL. The term is
true: the protein binds FPP and IPP, and GO places the accepted magnesium ion binding under it.
