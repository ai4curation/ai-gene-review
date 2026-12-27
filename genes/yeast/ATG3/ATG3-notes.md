# Curation Notes: Saccharomyces cerevisiae `ATG3` (`UniProtKB:P40344`)

## Founding Structural & Biochemical Benchmark for `PTHR12866:SF2`
- *S. cerevisiae* `ATG3` (`YNR007C` / `AUT1` / `APG3`, `P40344`, SV 1, 310 aa) is the founding member of the Atg8-PE conjugating E2 family (`PMID:9023185`, `PMID:11100732`, `PMID:15277523`), with crystal structures of apo `Atg3` (`PDB:2DYT`, `PMID:17227760`), `(Atg7-Atg3)2` (`PDB:4GSL`, `PMID:22055190`, `PMID:23142976`), and mechanistic proof of the E3-switched **`Thr213`** (`210-RTKTATI-216`) + **`Cys234`** (`231-IHPCKHA-237`) catalytic center (`PMID:23503366`).

## Key Curation Decisions
1. **SGD MOD description (`ATG3-deep-research-sgd.md`)**: Audited in `reference_review` as `HIGH` relevance and `VERIFIED` correctness—all four clauses match primary yeast studies.
2. **Root organelle policy on `GO:0005739` (`mitochondrion`, `IDA | PMID:30510114` & `IEA | GO_REF:0000044`)**: Both rows marked **`KEEP_AS_NON_CORE`** (conditional recruitment to mitochondria during respiratory nitrogen-starvation mitophagy, documented in `ATG3-uniprot.txt` `CC:SUBCELLULAR LOCATION`).
3. **14 `GO:0005515` `IPI` rows**: Removed per `protein_binding_policy` (noting cross-species human `MAP1LC3B` `Q9GZQ8` on `PMID:22056771`).
4. **`GO:0019776` (`IMP | PMID:11100732`) & `GO:0019787` (`IEA`) -> `MODIFY` to `GO:0141046`**; **`GO:0006612` (`IMP | PMID:11149920`) -> `MODIFY` to `GO:0006501`**.
