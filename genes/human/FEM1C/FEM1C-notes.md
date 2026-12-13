# FEM1C (human, UniProtKB:Q96JP0) — Research & Curation Notes

## Architecture and Family Placement (`PANTHER:PTHR24173:SF14`)
- Human `FEM1C` (`UniProtKB:Q96JP0`, 617 aa, sequence version 1) is an evolutionary conserved `CRL2` (`Cul2`–`Rbx1`–`Elongin B/C`) VHL-box Arg/C-degron substrate-recognition receptor (`PANTHER:PTHR24173:SF14`, Clade I of `PANTHER:PTHR24173`).
- Verified sequence determinants in `UniProtKB:Q96JP0` (`sv=1`):
  - Semi-open N-terminal ankyrin-repeat Arg/C-degron binding pocket anchored by **`Asp77`** (`76-FDGET-80`) and **`Asp126`** (`125-FDGH-128`), which coordinate the substrate's C-terminal arginine (`-K/R-X-R` and `-K/R-X-X-R` degrons) [PMID:33398170; PMID:33398168]. De novo human missense variants at `Asp126` (`p.Asp126His`, `p.Asp126Val`) abolish C-degron binding and cause a severe neurodevelopmental ataxia/speech disorder [PMID:36336956].
  - Lacks `FEM1B`'s interfacial `Zn2+`-coordinating Cys-degron triad (`Ala185`/`Leu186`/`Leu218` at the positions aligned to `FEM1B` `His185`/`Cys186`/`His218`).
  - C-terminal VHL box comprising BC-box hydrophobic anchor **`Leu586`** (`586-LQCLAARVI-594`) and `Cul2`-box **`Pro606`** (`605-IPEKLE-610`), mediating assembly with `ELOB`/`ELOC`, `CUL2`, and `RBX1` (`GO:0031462`), and enabling millisecond K48-linked polyubiquitin chain elongation with `UBE2R2`/`CDC34` [PMID:38326650].
- **Historical Symbol Collision (`PMID:11733146`)**:
  - Krakow et al. (2001) (`PMID:11733146`) cloned the 1,851-bp / 617-aa human `FEM1C` cDNA on chromosome `5q23.1` (`UniProtKB:Q96JP0`, which cites `PMID:11733146` with `ECO:0000269` for mRNA sequence and kidney/cardiac/cartilage tissue specificity) under the pre-HGNC symbol `"FEM1A"` before HGNC assigned `FEM1A` to the 669-aa chromosome `19p13.3` paralog (`UniProtKB:Q9BSK4`).

## Physiological Substrates
1. **UGA-Truncated Selenoproteins (`MSRB1`/`SEPX1`, `SEPHS2`, `SELK`; `PMID:26138980`, `PMID:29775578`)**:
   - `CRL2^FEM1C` was the founding DesCEND receptor shown to recognize C-terminal degrons exposed on prematurely terminated selenoproteins (`MSRB1`/`SEPX1`) generated when `UGA` fails to decode as selenocysteine [PMID:26138980; PMID:29775578].
2. **Basic Arg/C-Degron Substrates (`SIL1`, `OR51B2`) and `SLBP` (`PMID:29779948`, `PMID:33398168`, `PMID:33398170`, `PMID:28118078`)**:
   - `CRL2^FEM1C` recognizes C-terminal `-K/R-X-R` and `-K/R-X-X-R` degrons (including ER cochaperone `SIL1` when mislocalized to the cytosol) and ubiquitylates histone mRNA factor `SLBP` during the cell cycle [PMID:28118078; PMID:33398168; PMID:33398170].

## Audit of `FEM1C-deep-research-affinage.md`
- Scored `LOW_QUALITY` for automated grounding and excluded from `ACCEPT`/`NEW`/`MODIFY` annotations and `core_functions[].supported_by`, with **two** `WRONG_STATEMENT` `source_defects`:
  1. `molecular_activity` hallucinates BOTH `GO:0140096` (`catalytic activity, acting on a protein`) AND **`GO:0140097` (`catalytic activity, acting on DNA`)** on `FEM1C` while omitting even `GO:0060090` (`molecular adaptor activity`)! `FEM1C` is a non-catalytic `CRL2` substrate-recognition adaptor (`GO:1990756`) with zero protein or DNA catalytic activity.
  2. Narrative asserts `"The specific physiological substrates degraded through FEM1C in these neuronal and cancer contexts have not been identified in the available corpus"` while missing foundational `Science`/`Mol Cell`/`Cell`/`Cell Cycle` papers (`PMID:26138980`, `PMID:29775578`, `PMID:29779948`, `PMID:28118078`, `PMID:33398168`) that established truncated selenoproteins (`MSRB1`/`SEPX1`), `SIL1`, and `SLBP` as `CRL2^FEM1C` substrates.
