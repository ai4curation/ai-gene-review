# Subcellular Localization and Expression Survey for Human `DENND11` (`ENSG00000257093`, `UniProtKB:A4D1U4`)

Generated via `opencell_localization.py` querying the public OpenCell and Human Protein Atlas (`HPA`) JSON endpoints, alongside sequence analysis in `interpro/panther/PTHR31017/PTHR31017-bioinformatics/RESULTS.md`.

## Findings

1. **OpenCell (`opencell.czbiohub.org`)**: `DENND11` is not present as an endogenously tagged cell line in the OpenCell library (`HTTP 404 Not Found`).
2. **Human Protein Atlas (`ENSG00000257093`, `PMID:28495876`)**:
   - **Subcellular immunofluorescence**: HPA reports `Subcellular main location: ["Golgi apparatus"]` using antibodies `HPA029467` (`AB_10602915`) and `HPA061437` (`AB_2684517`), graded at `Reliability (IF): "Approved"` (lowest single-tier reliability level, below `Supported` and `Enhanced`). Because `"Approved"` immunofluorescence lacks orthogonal knockdown/CRISPR or independent-epitope validation and GOA carries no experimental HPA `Golgi apparatus` row for `A4D1U4`, this signal is treated as suggestive peripheral secretory-pathway enrichment rather than grounds for a `NEW` experimental cellular component assertion.
   - **Transcript distribution**: Broadly expressed across tissues (`RNA tissue distribution: "Detected in many"`, `"Low tissue specificity"`) and detected across all brain regions (`RNA brain regional distribution: "Detected in all"`), with single-cell enhancement in glial (`Microglia`: `189.3` nCPM; `Oligodendrocytes`: `102.8` nCPM) and neuronal (`48.6` nCPM) populations, consistent with somatodendritic and growth-cone expression of rat ortholog `LCHN` (`Dennd11`) in adult hippocampus (`PMID:17394467`).
3. **Sequence architecture (`A4D1U4`, 455 aa)**: Soluble tripartite `uDENN` (`15–187`)–`cDENN` (`214–362`)–`dDENN` (`364–455`) protein with no transmembrane helix (`maxKD19 = 1.637` starting at residue 267) and complete retention of the conserved `uDENN` β4–β5 catalytic arginine finger at `R147` (`140-154 PVESELERGARMKSV`) and `G114` (`avl9-G52` equivalent).
