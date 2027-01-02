# Curation Notes for Mouse `Atat1` (`UniProtKB:Q8K341`)

## 1. Identity, Orthology, and Active-Site Conservation
- **Gene / Protein**: Mouse `Atat1` (`MGI:1913869`, formerly `2610110G12Rik` / `Mec17`), canonical `UniProtKB:Q8K341` (`sequence_version: 1`, 421 aa), 1:1 Euarchontoglires ortholog of human `ATAT1` (`UniProtKB:Q5SQI0`, 95.2% catalytic-core identity; leaf `PTN000269097` in `PANTHER:PTHR12327:SF0`).
- **Active-site coordinates (`Q8K341`, 1-based, identical to human `Q5SQI0`)**:
  - `Gln58` (`Q58`), `Cys120` (`C120`), `Asp123` (`D123`), `Phe124` (`F124`), `131-QRHGHGR-137` (`Q131`, `R132`, `G134`, `G136`), `Asp157` (`D157`), `Arg158` (`R158`), `Lys162` (`K162`), and `Asn182`-`Phe183` (`N182`, `F183`) are 100% conserved with the structurally resolved human (`PDB:4GS4`, `4PK2`, `4PK3`, `4IF5`) and zebrafish (`PDB:4H6Z`, `4HKF`) αTAT1 catalytic cores [PMID:23071314, PMID:23071318, PMID:23105108, PMID:24906155].
- **In vivo mouse genetics**:
  - Whole-body `Atat1` knockout mice (`PMID:23720746`, `PMID:23748901`) are viable and fertile in females, but lose detectable alpha-tubulin Lys40 acetylation across brain, testis, sperm flagella, and fibroblasts, exhibiting impaired sperm motility/male subfertility (`GO:0007283`) and mild dentate gyrus distortion (`GO:0021542`).
  - Sensory-neuron conditional `Atat1` deletion (`Advillin-Cre`, `PMID:27976998`) abolishes sub-membrane cortical microtubule acetylation, increases cellular stiffness, and impairs cutaneous mechanosensation and mechanical pain (`GO:0009612`, `GO:0048265`), rescued by acetyl-mimic `Tuba1a[K40Q]`.

## 2. Key Curation Decisions & Upstream Defect Repairs
1. **Core Functions (`ACCEPT`)**:
   - `GO:0019799` (`tubulin N-acetyltransferase activity`), `GO:0071929` (`alpha-tubulin acetylation`), `GO:0005874` (`microtubule`), and `GO:0005829` (`cytosol`) are `ACCEPT`ed as core.
2. **Refinement of `GO:0016407` (`MODIFY` -> `GO:0019799`)**:
   - Under the 2026-11-14 Maintainer Ruling, `GO:0016407` (`acetyltransferase activity`, `IMP` `PMID:27976998`) is marked `MODIFY` to `GO:0019799` (`tubulin N-acetyltransferase activity`) because `PMID:27976998` directly demonstrates `Atat1`-dependent alpha-tubulin K40 acetyltransferase activity in mouse sensory neurons (and compares wild-type vs catalytically inactive `Atat1` and `Tuba1a[K40Q]`).
3. **Erroneous Annotations (`REMOVE` + `source_defects`)**:
   - `GO:0004468` (`L-lysine N6-acetyltransferase activity, acting on acetyl phosphate as donor`): Three orthology-transferred rows (`IEA` `GO_REF:0000107`, `ISO` `GO_REF:0000119`, `ISS` `GO_REF:0000024` from human `Q5SQI0`) inherit the wrong EC 2.3.1.32 free-lysine/acetyl-phosphate term; marked `REMOVE` (`propagation_review.root_cause: SOURCE_BAD`) with `source_defects` (`ENSEMBL`, `GO_CENTRAL`, `UNIPROT`) repointing to `GO:0019799`.
   - `GO:0016020` (`membrane`, `IDA` `PMID:27976998`, assigned by `MGI`): Morley et al. (2016) showed that **acetylated microtubules** form *"a prominent band under the membrane of sensory neuron cell bodies and axons"* (`PMID:27976998`); soluble ATAT1 acts on cortical microtubules, not within lipid membranes. Marked `REMOVE` with `MGI` `WRONG_TERM` `source_defects` repointing to `GO:0005874` (`microtubule`).
   - `GO:0005794` (`Golgi apparatus`, `ISO` `GO_REF:0000119` from `UniProtKB:Q5SQI0`): Stale/ungrounded `ISO` transfer (`propagation_review.root_cause: SOURCE_STALE_OR_MISSING`), as donor `UniProtKB:Q5SQI0` carries no `GO:0005794` annotation in GOA or Swiss-Prot. Marked `REMOVE` with `GO_CENTRAL` `DELETE_ROW` (respecting the Root Organelle Rule by never using `MODIFY` or `TOO_GENERAL` on `GO:0005794`).
4. **Entailed Umbrella Compartments (`TOO_GENERAL`) & Contextual Roles (`KEEP_AS_NON_CORE`)**:
   - `GO:0005737` (`cytoplasm`, entailed by `GO:0005829` `cytosol`) and `GO:0005856` (`cytoskeleton`, entailed by `GO:0005874` `microtubule`) are `TOO_GENERAL`.
   - Specialized cellular sites (`GO:0005819`, `GO:0072686`, `GO:0005905`, `GO:0005925`, `GO:0030424`, `GO:0097427`) and downstream physiological/developmental processes (`GO:0000226`, `GO:0070507`, `GO:0007283`, `GO:0009612`, `GO:0021542`, `GO:0045598`, `GO:0048265`, `GO:0048666`, `GO:1900227`) are `KEEP_AS_NON_CORE`.
