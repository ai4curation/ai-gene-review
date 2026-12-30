# ATP4A Research & Curation Notes (UniProtKB:P20648)

## 2026-12-14 — PANTHER:PTHR43294 Family Review & Complete Curation

### Summary of Gene Identity and Mechanism
- **Gene / Protein**: `ATP4A` (`UniProtKB:P20648`, 1,035 aa, sequence version 5; `PANTHER:PTHR43294:SF10`), catalytic alpha subunit of the human gastric H+/K+-exchanging P2C-type ATPase (`EC 7.2.2.19`).
- **Obligate Heterodimer**: Forms a heterodimeric complex (`GO:0005889` `potassium:proton exchanging ATPase complex`) with the heavily glycosylated gastric beta subunit `ATP4B` (`UniProtKB:P51164`), required for ER exit, structural stabilization, and prevention of reverse E2P-to-E1P transition (`PMID:29618813`).
- **Catalytic & Cation-Selectivity Architecture** (`file:interpro/panther/PTHR43294/PTHR43294-bioinformatics/RESULTS.md` and `file:genes/human/ATP4A/ATP4A-phylo.yaml`):
  - Retains all canonical P-type ATPase catalytic motifs: A-domain `TGES` dephosphorylation glutamate `Glu232` (`PANTHER:PTHR43294#a_domain_tges_glu`), P-domain `DKTGTLT` phosphorylation aspartate `Asp387` (`PANTHER:PTHR43294#p_domain_dktgt_asp`), and P-domain `TGDGVND` Mg2+-coordinating aspartate `Asp728` (`PANTHER:PTHR43294#p_domain_tgdgvnd_mg`).
  - Substitutes the Na+/K+-ATPase TM5 serine (`Ser782` in `ATP1A1`, `PANTHER:PTHR43294#tm5_nak_selectivity_ser`) with a tethered positively charged lysine, `Lys793` in full-length human `ATP4A` (`Lys791` in mature pig numbering, `PANTHER:PTHR43294#tm5_hk_tethered_lys`), paired with TM6 acidic counterion `Glu822` (`Glu820` in pig numbering, `PANTHER:PTHR43294#tm6_gastric_counterion_glu`).
  - As demonstrated structurally at 2.8 A resolution (`PMID:29618813`), the salt bridge between `Lys791` and `Glu820` (`Lys793` and `Glu822` in human `ATP4A`) fixes the cation-binding site in an electroneutral `1 H+ : 1 K+` configuration at extreme luminal acidity (`pH ~1`), occluding a single `K+` (`Rb+` congener) in E2P and blocking the `3 Na+ : 2 K+` electrogenic mode of `ATP1A1`-`ATP1A4` (`PMID:29618813`, `PMID:15644331`).
- **Subcellular Localization & Physiology**:
  - Expressed specifically in gastric parietal cells (`PMID:2160952`, `PMID:24188822`), cycling between intracellular tubulovesicles in resting cells and the apical canalicular microvillar plasma membrane upon secretagogue stimulation (`PMID:24188822`).
  - Pharmacological target of covalent proton pump inhibitors (omeprazole, targeting luminal-vestibule `Cys815` in human full-length numbering / `Cys813` in pig numbering) and potassium-competitive acid blockers (vonoprazan and SCH28080; `PMID:29618813`).
  - Homozygous `ATP4A` p.Arg703Cys causes familial gastric hypochlorhydria, iron-deficiency anemia, hypergastrinemia, and neuroendocrine gastric carcinoid tumors (`PMID:25678551`).

### Key Annotation Verdicts
- **Removed False-Positive PAINT Na+/K+-ATPase Propagations (`PTN000643123`)**:
  - `GO:0036376` (`sodium ion export across plasma membrane`), `GO:0006883` (`intracellular sodium ion homeostasis`), and `GO:0030007` (`intracellular potassium ion homeostasis`) are over-propagated from `PTN000643123` (`P2C` ancestor). `ATP4A` lacks Na+-export activity (`Lys793`/`Glu822` tethered counterion) and mediates vectorial luminal acid secretion coupled to luminal K+ recycling at the apical canalicular membrane rather than bulk intracellular Na+ or K+ homeostasis (`PTHR43294-review.yaml`).
- **Removed Tear Proteomics Artifact**:
  - `GO:0005576` (`extracellular region`, `HDA`, `PMID:22664934`): 10-transmembrane polytopic membrane pump (`ATP4A`) misassigned to soluble extracellular region from mass-spectrometric shotgun tear proteomics (`PMID:22664934`).
- **Added Missing Complex Annotation**:
  - `GO:0005889` (`potassium:proton exchanging ATPase complex`, `action: NEW`): `ATP4A` is the canonical catalytic alpha subunit of the heterodimeric gastric H+/K+-ATPase complex (`ATP4A:ATP4B`, `PMID:29618813`), whereas `ATP12A` already carries `GO:0005889` in GOA.

### Affinage Deep-Research Audit (`ATP4A-deep-research-affinage.md`)
- Useful synthesis of gastric acid-secretion loss in `Atp4a-/-` mice (`PMID:16048577`) and human familial type I gastric neuroendocrine tumor pathology caused by homozygous `ATP4A` p.Arg703Cys (`PMID:25678551`).
- Audited three `source_defects` (`AFFINAGE`):
  1. `WRONG_STATEMENT` (`CERTAIN`): Repeats the domain-annotation error from `PMID:25678551` (`"a homozygous transmembrane-domain missense mutation (p.Arg703Cys)"` / `"located in a transmembrane domain"`), whereas in human `ATP4A` (`UniProtKB:P20648`) `Arg703` resides deep inside the cytoplasmic P-domain (`TOPO_DOM 350..783`, upstream of `Asp728` in `TGDGVND`; TM4 and TM5 span `332..349` and `784..803`).
  2. `OVERINTERPRETATION` (`PROBABLE`): Elevates non-mammalian *Xenopus* embryonic gastrocoel roof plate / mucociliary epidermis `atp4a` knockdown phenotypes (`"Beyond the stomach, ATP4A acts upstream of Wnt/β-catenin signaling to induce Foxj1 and drive motile ciliogenesis"`) and vocal-fold leukoplakia bile-acid signaling into the top-level human mechanistic model, while omitting the obligate `ATP4B` beta subunit (`partners: *(none)*`) and the 2.8 A gastric H+/K+-ATPase crystal structure (`PMID:29618813`).
  3. `OTHER` (`CERTAIN`): Grounding profile outputs generic `goslim_generic` terms (`GO:0005215 transporter activity`, `GO:0140657 ATP-dependent activity`, `GO:0005886 plasma membrane`) rather than specific GO catalytic/complex descriptors (`GO:0008900`, `GO:0005889`).
