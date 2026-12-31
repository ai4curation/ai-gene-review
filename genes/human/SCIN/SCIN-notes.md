# SCIN (Human Scinderin / Adseverin, `UniProtKB:Q9Y6U3`) Curation Notes

## 1. Modular Architecture & Active-Site Conservation (`PANTHER:PTHR11977:SF78`)
- **Architecture**: 715-aa cytoplasmic six-domain gelsolin-like protein (`G1`–`G6` / `A1`–`A6`) lacking a C-terminal villin headpiece (`VHP`) and lacking the N-terminal secretory signal peptide and C-terminal helical latch extension (`C-tail`) of plasma/cytoplasmic gelsolin (`GSN`) ([PMID:8547642](https://pubmed.ncbi.nlm.nih.gov/8547642/); [PMID:19666531](https://pubmed.ncbi.nlm.nih.gov/19666531/); [PMID:26365202](https://pubmed.ncbi.nlm.nih.gov/26365202/)).
- **PANTHER 19.0 Residue Sites**:
  - `g1_calcium_severing_triad`: **100% retained** — `Asp44`, `Glu74`, `Asp86` (aligning to `GSN` `P06396` `Asp93`, `Glu124`, `Asp136`).
  - `g2_calcium_activation_dyad`: **100% retained** — `Asp164`, `Glu186` (aligning to `GSN` `P06396` `Asp214`, `Glu236`).
  - `vhp_actin_bundling_patch`: **Absent** (`-` at `VIL1` `Lys789`), consistent with scinderin functioning as a dedicated `Ca2+`-activated severing/capping factor rather than a headpiece-mediated F-actin bundler.

## 2. Biochemical & Cellular Functions
- **Ca2+-Activated F-Actin Severing, Barbed-End Capping, and Phospholipid Regulation**:
  - Scinderin/adseverin severs preexisting F-actin filaments and caps barbed ends in a `Ca2+`-dependent manner, and can nucleate pointed-end elongation from `G-actin` dimers in vitro at micromolar `Ca2+` ([PMID:8547642](https://pubmed.ncbi.nlm.nih.gov/8547642/); [PMID:19666531](https://pubmed.ncbi.nlm.nih.gov/19666531/); [PMID:26365202](https://pubmed.ncbi.nlm.nih.gov/26365202/)).
  - Binding to phosphatidylinositol 4,5-bisphosphate (`PIP2`, via conserved polybasic patches `112–119` and `138–146` in `A1`–`A2`) and phosphatidylserine inhibits `Ca2+`-induced F-actin severing ([PMID:8547642](https://pubmed.ncbi.nlm.nih.gov/8547642/)).
  - Crystal structures of the activated C-terminal half (`A4`–`A6`, [PMID:19666531](https://pubmed.ncbi.nlm.nih.gov/19666531/)) and `Ca2+`-free N-terminal half (`A1`–`A3`, [PMID:26365202](https://pubmed.ncbi.nlm.nih.gov/26365202/)) revealed that unlike gelsolin (which lacks its C-terminal latch helix in adseverin and contacts actin primarily via `G4`), adseverin contacts actin via a basic patch on `A5` while conserving the `Ca2+`-controlled conformational opening of `A1`–`A3`.
- **Cortical Actin Disassembly in Regulated Exocytosis & Secretory Cells**:
  - Enriched beneath the plasma membrane (cell cortex) of neuroendocrine chromaffin cells, platelets, airway mucin-secreting goblet cells, and renal collecting-duct cells, where `Ca2+` influx triggers scinderin-mediated severing of the subplasmalemmal cortical F-actin barrier to facilitate secretory-vesicle exocytosis (e.g., serotonin release from permeabilized platelets, [PMID:8547642](https://pubmed.ncbi.nlm.nih.gov/8547642/)).
- **Megakaryocyte Maturation, Osteoclast Podosomes, and Chondrocyte Differentiation**:
  - Re-expression of human `SCIN` in scinderin-deficient megakaryoblastic leukemia (`MEG-01`) cells severs cortical F-actin, activates Rac2/PAK/JNK and ERK signaling, induces polyploidization, megakaryocyte differentiation, apoptosis with platelet-like particle release, and suppresses proliferation/tumorigenesis ([PMID:11568009](https://pubmed.ncbi.nlm.nih.gov/11568009/)).
  - Orthologous mammalian `Scin` localizes to osteoclast podosome belts/actin rings during RANKL-induced osteoclastogenesis and modulates chondrocyte differentiation.

## 3. External Source Audit (`SCIN-deep-research-affinage.md`)
- `SCIN-deep-research-affinage.md` accurately cites the X-ray crystal structures of adseverin (`A4`–`A6` [PMID:19666531](https://pubmed.ncbi.nlm.nih.gov/19666531/) and `A1`–`A3` [PMID:26365202](https://pubmed.ncbi.nlm.nih.gov/26365202/)) and megakaryoblastic differentiation ([PMID:11568009](https://pubmed.ncbi.nlm.nih.gov/11568009/)), but devotes disproportionate space to cancer cell-line `SCIN` knockdown/miRNA proliferation studies while omitting scinderin's canonical physiological role in `Ca2+`-regulated cortical F-actin disassembly during regulated exocytosis ([PMID:8547642](https://pubmed.ncbi.nlm.nih.gov/8547642/)) and using coarse GO slim terms (`GO:0008092`, `GO:0005856`).
