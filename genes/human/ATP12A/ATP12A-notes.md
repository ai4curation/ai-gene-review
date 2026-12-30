# ATP12A Research & Curation Notes (UniProtKB:P54707)

## 2026-12-14 — PANTHER:PTHR43294 Family Review & Complete Curation

### Summary of Gene Identity and Mechanism
- **Gene / Protein**: `ATP12A` (`ATP1AL1`; `UniProtKB:P54707`, 1,039 aa canonical isoform 1, sequence version 3; `PANTHER:PTHR43294:SF1`), catalytic alpha subunit of the human non-gastric H+/K+-exchanging P2C-type ATPase (`EC 7.2.2.19`).
- **Subunit Assembly & Apical Polarity**:
  - Unlike gastric `ATP4A` (which pairs exclusively with `ATP4B`), human `ATP12A` assembles primarily with `ATP1B1` (`NKbeta1`) in native human prostate and kidney epithelia (`PMID:16525125`) and can also assemble functionally with `ATP1B3` or heterologously with `ATP4B` (`PMID:12055100`, `PMID:16914892`, `PMID:8853415`, `PMID:7485470`).
  - Strictly targeted to the **apical plasma membrane** (`GO:0016324`) of polarized epithelial cells (`PMID:16914892`, `PMID:16525125`, `PMID:26823428`, `PMID:30333310`); its extracellular TM3-TM4 loop directs apical sorting in polarized renal MDCK cells (`PMID:16914892`).
- **Catalytic & Cation-Selectivity Profile** (`file:interpro/panther/PTHR43294/PTHR43294-bioinformatics/RESULTS.md` and `file:genes/human/ATP12A/ATP12A-phylo.yaml`):
  - Retains A-domain `TGES` `Glu236` (`PANTHER:PTHR43294#a_domain_tges_glu`), P-domain `DKTGTLT` `Asp391` (`PANTHER:PTHR43294#p_domain_dktgt_asp`), and P-domain `TGDGVND` `Asp732` (`PANTHER:PTHR43294#p_domain_tgdgvnd_mg`).
  - Carries the H+/K+-ATPase TM5 tethered lysine `Lys797` (`PANTHER:PTHR43294#tm5_hk_tethered_lys`, substituting `ATP1A1` `Ser782`), **but** retains `Asp826` (rather than gastric `ATP4A`'s longer-side-chain `Glu822`, `PANTHER:PTHR43294#tm6_gastric_counterion_glu`) in TM6 (`DMVPAISLAYEAAESDIMKRQPR`).
  - This intermediate `Lys797` + `Asp826` coordination explains why `ATP12A` functions primarily as a moderately ouabain-sensitive, SCH28080-insensitive electroneutral apical `H+/K+` exchanger (`PMID:7485470`, `PMID:8853415`, `PMID:11341842`, `PMID:26823428`, `PMID:30333310`) while also permitting measurable `Na+` transport in Na+/K+-pump-deficient cells or low-proton media (`PMID:9774385`, `PMID:11341842`).
- **Human Airway & Cystic Fibrosis Physiology**:
  - In human airway surface epithelia and submucosal glands, apical `ATP12A` secretes `H+` into airway surface liquid (ASL); unchecked `ATP12A` proton secretion in the absence of `CFTR`-mediated `HCO3-` secretion hyperacidifies ASL in cystic fibrosis and impairs host bacterial killing (`PMID:26823428`, `PMID:30333310`).

### Key Annotation Verdicts
- **Accepted Core Non-Gastric H+/K+ Exchange & Apical Localization**:
  - `GO:0008900` (`P-type potassium:proton transporter activity`), `GO:1902600` (`proton transmembrane transport`), `GO:1990573` (`potassium ion import across plasma membrane`), `GO:0005889` (`potassium:proton exchanging ATPase complex`), and `GO:0016324` (`apical plasma membrane`) are `ACCEPT`ed as core functions (`PMID:7485470`, `PMID:8853415`, `PMID:11341842`, `PMID:16914892`, `PMID:26823428`).
- **Retained Secondary Na+/K+ Transport as `KEEP_AS_NON_CORE`**:
  - `GO:0005391` (`P-type sodium:potassium-exchanging transporter activity`, `PMID:9774385`, `PMID:11341842`), its `GO_REF:0000108` entailment `GO:0010248`, and `PTN000643123` IBAs `GO:0036376` (`sodium ion export across plasma membrane`) and `GO:0006883` (`intracellular sodium ion homeostasis`) reflect a genuine, experimentally demonstrated secondary `Na+`/`K+` transport mode (`PMID:9774385`, `PMID:11341842`) consistent with `SF1` gating in `PTHR43294-review.yaml` (`KEEP_AS_NON_CORE` per `projects/ENZYME_SPECIFICITY.md`).
- **Removed False-Positive Annotations**:
  - `GO:0016323` (`basolateral plasma membrane`, `IEA` `GO_REF:0000107` from mouse `Q9Z1W8`): Human `ATP12A` is strictly apical in native human airway, prostate, and renal epithelia (`PMID:16914892`, `PMID:16525125`, `PMID:30333310`), whereas basolateral Na+/K+-ATPase (`ATP1A1`) occupies the basolateral membrane (`PMID:30333310`).
  - `GO:0030007` (`intracellular potassium ion homeostasis`, `IBA` `PTN000643123`): Apical `ATP12A` mediates transepithelial luminal `K+` absorption and luminal `H+` secretion (`PMID:26823428`, `PMID:30333310`), not bulk intracellular `K+` homeostasis (`PTHR43294-review.yaml`).

### Affinage Deep-Research Audit (`ATP12A-deep-research-affinage.md`)
- Comprehensive coverage of native apical localization and `ATP1B1` subunit dependency in vivo (`PMID:16525125`, `PMID:30333310`), cystic fibrosis airway surface liquid acidification (`PMID:30333310`), and secondary Na+/K+ exchange capacity in heterologous systems (`PMID:9774385`, `PMID:12055100`).
- Audited two `source_defects` (`AFFINAGE`):
  1. `OVERINTERPRETATION` (`PROBABLE`): Grounding profile asserts `GO:0005783 endoplasmic reticulum` and `GO:0005764 lysosome` as native subcellular localizations (`"when expressed in isolation it is retained in the endoplasmic reticulum"` and `"recruited to lysosomes under cAMP/PKA signaling as an alternative acidification route"`), conflating ER quality-control retention of unassembled alpha monomer (`PMID:7485470`, `PMID:8853415`) and conditional glial lysosomal recruitment under v-ATPase blockade with native apical epithelial function (`GO:0016324`).
  2. `OTHER` (`CERTAIN`): Grounding profile outputs generic `goslim_generic` terms (`GO:0140657`, `GO:0005215`, `GO:0016787`) instead of `GO:0008900`/`GO:0016324`, and lists promoter transcription regulators (`HDAC6, RELA, NFKB1`) as `ATP12A` polypeptide partners alongside beta subunits.
