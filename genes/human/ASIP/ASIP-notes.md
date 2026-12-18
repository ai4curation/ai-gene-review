# Curation Notes for Human ASIP (`UniProtKB:P42127`)

## 1. Family & Sequence Architecture (`PANTHER:PTHR16551:SF1`)
- **Precursor & Mature Chain**: 132 aa (`P42127`, sequence version 1); signal peptide `1-22`, secreted mature uncleaved paracrine protein `23-132`.
- **Subfamily Architecture**: Retains a basic central patch and proline-rich region (`Pro77-Pro86`) that engage the melanocyte transmembrane accessory coreceptor **Attractin (`ATRN`)** (`PMID:11137996`), paired with a 40-residue C-terminal **inhibitor cystine knot (`ICK`)** domain (`Cys93-Cys132`, five disulfides: `Cys93-Cys108`, `Cys100-Cys114`, `Cys107-Cys125`, `Cys111-Cys132`, `Cys116-Cys123`).
- **Active-Loop Pharmacophore & Conformational Switch**: Displays `Arg117-Phe118-Phe119` inside the `Cys116-Cys123` beta-hairpin; NMR structures of human `ASIP(80-132)` (`PDB:1Y7J`, `PDB:1Y7K`; `PMID:15701517`) show that a minor conformer containing two `cis` peptide bonds at `Pro102-Pro103` and `Ala104-Pro105` is required for orthosteric activity across melanocortin receptors (`PMID:15701517`, `PMID:20560662`).

## 2. GO Ontology Sign Audit (`projects/LIGANDS_IN_SIGNALING.md`)
- Human ASIP is a **competitive antagonist and inverse agonist** at `MC1R` physiologically (`PMID:7757071`, `PMID:11833005`, `PMID:36536132`) and at `MC3R`/`MC4R` biochemically or upon ectopic `ITCH-ASIP` promoter duplication (`PMID:12860205`, `PMID:15701517`, `PMID:36536132`).
- In GO, `GO:0048019` (`receptor antagonist activity`) sits under `GO:0030547` (`signaling receptor inhibitor activity`), whereas `GO:0048018` (`receptor ligand activity`) and `GO:0005184` (`neuropeptide hormone activity`) sit under `GO:0030546` (`signaling receptor activator activity`).
- Accordingly, core molecular function is anchored to **`GO:0048019`** (`receptor antagonist activity`), and we propose `melanocortin receptor inverse agonist activity` under `GO:0030547`.
- The PAINT `IBA` for `GO:0005184` (`neuropeptide hormone activity`) at the pre-Euteleostomi duplication root `PANTHER:PTN000421821` is `REMOVE`d because all three experimental seeds sit in the paralogous `AGRP` branch `PANTHER:PTN002703177` and wild-type `ASIP` is a cutaneous paracrine antagonist (`ASIP-phylo.yaml`, `PTHR16551-tree-nodes.yaml`).

## 3. External Provider Audit (`ASIP-deep-research-affinage.md`)
- Rated `correctness: LOW_QUALITY` (`relevance: LOW`) and **not cited in `supported_by`**.
- **Severe Symbol-Collision Contamination**: 9 of 16 retrieved papers (`PMID:9763423`, `PMID:11447115`, `PMID:12045219`, `PMID:12203721`, `PMID:11060229`, `PMID:16493684`, `PMID:16091846`, `PMID:11642408`, `PMID:18055550`) investigate **`PARD3`** (`UniProtKB:Q8TEW0`, chr `10p11.2`, legacy alias `ASIP` = *atypical PKC isotype-specific interacting protein* / `PAR-3`) rather than Agouti-signaling protein `ASIP` (`UniProtKB:P42127`, chr `20q11.22`). Affinage conflated both genes into a chimeric narrative and grounded `P42127` to `GO:0060090` (`molecular adaptor activity`) and `GO:0005886` (`plasma membrane`) while omitting `GO:0048019`, `MC1R`, and `ATRN`. Recorded as structured `AFFINAGE` `source_defects`.

## 4. Reconciled Annotation Action Summary (`ASIP-ai-review.yaml`)
- **Total reviewed entries**: `26` (`25` existing GOA rows + `1` `NEW` row):
  - `ACCEPT`: `13` (`GO:0005576` x4, `GO:0031779` x2, `GO:0048019` x2, `GO:0048022` x1, `GO:0070996` x2, `GO:0106072` x2)
  - `KEEP_AS_NON_CORE`: `3` (`GO:0007267`, `GO:0031781`, `GO:0031782`)
  - `MODIFY`: `3` (`GO:0007165` -> `GO:0106072`; `GO:0042438` x2 -> `GO:0048022`)
  - `TOO_GENERAL`: `2` (`GO:0005102` x2)
  - `MARK_AS_OVER_ANNOTATED`: `2` (`GO:0009755`, `GO:0048023`)
  - `REMOVE`: `2` (`GO:0005184` PAINT paralog over-propagation; `GO:0006091` legacy PINC linkage misannotation from `PMID:7937887`)
  - `NEW`: `1` (`GO:0043473` `pigmentation` `ISS` from `UniProtKB:Q03288` / `PMID:7757071` / `PMID:11833005`)
