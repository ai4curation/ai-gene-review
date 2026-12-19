# ATG12B (Arabidopsis thaliana, UniProtKB:Q9LVK3) curation notes

## 2026-12-13 Batch 45 PTHR13385 family-aligned review

- **Subfamily & architecture**: `Q9LVK3` (`AT3G13970`, `94 aa`, `SV=1`) belongs to Brassicaceae `PANTHER:PTHR13385:SF7` (leaf `PANTHER:PTN000333117`, sister to *Arabidopsis* `ATG12A` `Q8S924` in `PTHR13385:SF0`). Verified from `ATG12B-uniprot.txt` and `interpro/panther/PTHR13385/PTHR13385-bioinformatics/RESULTS.md`: compact UBL fold spanning residues `1..94` (`PDB:1WZ3`, `PDB:7EU4`), terminating at exposed `Gly94` (`91-MAWG-94`), with conserved `ATG3` AIM12-binding pocket (`Lys11`, `Lys29`, `Phe30`) and `ATG5`-interface/continuous-patch residues (`Gly20`, `Phe62`, `Asp67`, `Trp93`).
- **Experimental literature**:
  - Suzuki et al. 2005 (`PMID:16874047`) solved the 1.8 A crystal structure of *Arabidopsis* ATG12B (`PDB:1WZ3`) and established the plant ATG12 conjugation system.
  - Chung et al. 2010 (`PMID:20136727`) demonstrated using single and double *atg12a* / *atg12b* mutants that `ATG12B` predominates in forming the `ATG12–ATG5` conjugate during basal nutrient-replete growth whereas `ATG12A` predominates during induced autophagy, and that the `ATG12–ATG5` adduct is essential for `ATG8–PE` lipidation and plant autophagosome formation.
  - Matoba & Noda 2021 (`PMID:34193767`) solved the crystal structure of plant `ATG12b` bound to the Asp-Met `AIM12` motif of `ATG3` (`PDB:7EU4`) and validated the E2–E3 interface by mutagenesis.
- **Key annotation & defect decisions (all 17 GOA rows covered)**:
  - `GO:0003674` (`ND`, `GO_REF:0000015`, `TAIR`): `REMOVE` (`nd_case: STALE`) with `TAIR` `source_defects`, citing `PMID:16874047`, `PMID:20136727`, and `PMID:34193767`.
  - `GO:0009507` (`chloroplast`, `ISM`, `GO_REF:0000122`, `TAIR`): `REMOVE` false-positive `AtSubP` sequence prediction (`Q9LVK3` folds from `Met1` to `Gly94` in `PDB:1WZ3` with no plastid transit peptide) with `TAIR` `source_defects`.
  - `GO:0034727` (`PMN`, `IBA`) and `GO:0061723` (`glycophagy`, `IBA`): `REMOVE` (`PROPAGATION_BAD`, `LINEAGE_OR_TAXON_MISMATCH`) with `GO_CENTRAL` `source_defects` — land plants lack both yeast `Nvj1–Vac8` nucleus-vacuole junctions (`PMID:18701704`) and cytosolic glycogen (`PMID:24265594`).
  - `GO:0034045` (`IBA`): `MODIFY` -> `GO:0061908` (`phagophore`); `GO:0005737` (`IEA`): `TOO_GENERAL`; `GO:0005515` (`IPI` with `Q0WWQ1` `ATG3`, `PMID:23238393`): `REMOVE` under `protein_binding_policy`.
  - Recorded `UNIPROT` `CC:FUNCTION` `WRONG_STATEMENT` `source_defects` on `Q9LVK3` for asserting the fungal-specific cytoplasm-to-vacuole targeting (`Cvt`) pathway in *Arabidopsis*.
