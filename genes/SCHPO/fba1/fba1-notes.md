# fba1 (S. pombe, UniProt P36580, SPBC19C2.07) notes

Role in module `emp_glycolysis`: fructose-bisphosphate aldolase step (EC 4.1.2.13); S. cerevisiae counterpart FBA1 (also class II).

## Evidence
- Class II (Zn-dependent) aldolase [source: file:SCHPO/fba1/fba1-uniprot.txt "SIMILARITY: Belongs to the class II fructose-bisphosphate aldolase"]; 2 Zn2+ per subunit by similarity [source: file:SCHPO/fba1/fba1-uniprot.txt "Note=Binds 2 Zn(2+) ions per subunit. One is catalytic and the other"].
- Reversible: condensation in gluconeogenesis and cleavage in glycolysis [source: file:SCHPO/fba1/fba1-uniprot.txt "(G3P) to form fructose 1,6-bisphosphate (FBP) in gluconeogenesis and"].
- Essential gene; CRISPRi knockdown accumulates FBP [source: PMID:39378339 "As expected, fba1-KD caused an accumulation of its substrate, FBP, by 2.4-fold."]; class II enzyme unrelated to human class I [source: PMID:39378339 "Fission yeast has a Class II aldolase that exhibits no sequence similarity to human Class I aldolases"].
- Knockdown also raised S7P and IMP but not G3P, suggesting rerouting through the PPP (same paper).
- Cytosol and nucleus in the ORFeome screen [source: PMID:16823372 "we determined the localization of 4,431 proteins"].

## Curation decisions
- IMP to obsolete GO:0061621 -> MODIFY to GO:0006096.
- aldehyde-lyase activity (IEA) -> MODIFY to GO:0004332.
- Zinc ion binding kept non-core (by-similarity cofactor; S. cerevisiae FBA1 review ACCEPTed it because budding yeast has zinc-proteome data).


## PANTHER 19.0 IBA Phylogenetic Context Audit (2026-12-23)

- Generated `fba1-phylo.yaml` (`PTHR30559:SF0`, leaf `PTN000777984`, 358 aa, `0` duplications below family-root `PTN007827492` and Eukaryota speciation `PTN001254576`; family review `interpro/panther/PTHR30559/PTHR30559-review.yaml` assessed `COHERENT`).
- Added structured `propagation_review` and verbatim `fba1-phylo.yaml` + `PTHR30559-review.yaml` quotes across all 5 GOA `IBA` rows while preserving all text quoted by `PTHR30559-review.yaml`:
  - `GO:0004332` (`ACCEPT`, `NO_FAILURE_CORE`, `PTN001254576`, 3/3 seeds, `self_seed: true`, `target_in_seed_clade: true`), `GO:0006096` (`ACCEPT`, `NO_FAILURE_CORE`, `PTN001254576`, 3/3 seeds, `self_seed: true`, `target_in_seed_clade: true`), and `GO:0005829` (`ACCEPT`, `NO_FAILURE_CORE`, `PTN007827492`, 2/2 seeds, `target_in_seed_clade: true`).
  - `GO:0006094` (`ACCEPT`, `NO_FAILURE_CORE`, single seed *S. cerevisiae* `FBA1` `SGD:S000001543`, `target_in_seed_clade: false`, 67% identity over 352 cols; reversible sole aldolase) and `GO:0008270` (`KEEP_AS_NON_CORE`, `NO_FAILURE_NON_CORE`, single seed *E. coli* `FbaA` `P0AB71`, `target_in_seed_clade: false`, 50% identity over 355 cols; conserved class II Zn2+ cofactor).
