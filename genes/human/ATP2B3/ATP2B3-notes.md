# Curation Notes — human `ATP2B3` (`UniProtKB:Q16720`, `PANTHER:PTHR24093:SF284`)

## 2026-12-14 — Initial `PANTHER:PTHR24093` clade-spanning curation (`COMPLETE`)

### 1. Gene identity, phylogenetic placement, and conserved catalytic/regulatory motifs
- **Gene / accession**: Human `ATP2B3` (`HGNC:816`, Xq28, `UniProtKB:Q16720`, canonical isoform XB / 3b `Q16720-1` = 1220 aa; C-terminally truncated 3a `Q16720-2` = 1173 aa; `PMID:8765088`).
- **PANTHER 19.0 placement**: Leaf `PTN002515597` in subfamily `PTHR24093:SF284` (*PLASMA MEMBRANE CALCIUM-TRANSPORTING ATPASE 3*), within vertebrate PMCA radiation node `PTN007772950` (`ATP2B1`–`ATP2B4`), metazoan P2B clade `PTN001184751`, and `PTHR24093` root `PTN000642960`.
- **Conserved native-sequence motifs** (from `interpro/panther/PTHR24093/PTHR24093-bioinformatics/RESULTS.md`, 1-based Met1-inclusive on canonical `Q16720` 1220 aa):
  - Actuator (A-domain) dephosphorylation loop: `245-TGES-248` (`Glu247`).
  - TM4 high-affinity single `Ca2+` Site II ligand: `430-PEGLP-434` (`Glu431`; immediately downstream of the adrenal aldosterone-producing adenoma somatic deletion hotspot `Leu425_Val426del` in TM4, `PMID:23416519`, `PMID:27035656`).
  - P-domain catalytic phosphorylation aspartate: `473-DKTGTLT-479` (`Asp473`; adjacent to ataxia-associated `Arg482His`, `PMID:25953895`).
  - P-domain `Mg2+`-binding loop: `792-TGDGTND-798` (`Asp794`, `Asp798`).
  - TM6 `Ca2+` Site II ligands: `886-WVNLIMD-892` (`Asn888`, `Asp892`).
  - C-terminal autoinhibitory calmodulin-binding domain (`CaMBD`) anchor: `Trp1104` (`1104-WFRGLNR-1110`; X-linked congenital cerebellar ataxia mutation `Gly1107Asp` sits three residues downstream inside this motif and creates steric/electrostatic clashes with calmodulin `Leu112`/`Glu114`, `PMID:22912398`).
  - Canonical 3b C-terminal class-I PDZ-binding motif: `1217-ETSL-1220` (`ETSL`).

### 2. Tissue-restricted physiological roles and human disease mechanisms
- **Neuronal & cerebellar presynaptic `Ca2+` clearance**: `ATP2B3` mRNA is strongly enriched in human brain (`PMID:8765088`), where PMCA3 concentrates in cerebellar granule-cell parallel-fiber presynaptic terminals synapsing onto Purkinje dendrites (`PMID:22912398`, complementary to postsynaptic dendritic `ATP2B2`/PMCA2). Hemizygous missense mutations in `ATP2B3` — notably `p.Gly1107Asp` inside the C-terminal `CaMBD` (`PMID:22912398`) and catalytic-domain/regulatory variants such as `p.Arg482His` (`PMID:25953895`) — slow post-transient cytosolic `Ca2+` clearance and cause X-linked congenital cerebellar ataxia (SCAX1).
- **Adrenal zona glomerulosa membrane potential & aldosterone-producing adenomas (APAs)**: `ATP2B3` is also expressed in adrenal cortex zona glomerulosa cells (`PMID:23416519`). Somatic in-frame deletions in TM4 (such as `p.Leu425_Val426del`, just N-terminal to `430-PEGLP-434`) abolish physiological `Ca2+` export AND create an aberrant `Na+`-permeable inward leak current that depolarizes the plasma membrane, opens voltage-gated `Ca2+` channels, elevates cytosolic `Ca2+`, upregulates `CYP11B2` (aldosterone synthase), and drives autonomous aldosterone secretion and secondary hypertension (`PMID:23416519`, `PMID:27035656`).
- **Isoform-selective 14-3-3 inhibition**: Unlike `ATP2B2` (which binds neither) and `ATP2B1` (which binds `14-3-3epsilon` but not `14-3-3zeta`), `ATP2B3` binds BOTH `14-3-3epsilon` (`YWHAE`) and `14-3-3zeta` (`YWHAZ`) in a phosphorylation-independent manner, inhibiting its `Ca2+`-extrusion activity (`PMID:18029012`).

### 3. Key annotation review decisions (`45` GOA rows) and upstream `SynGO` defect audit
- **`SynGO` heterologous-cell over-contextualization on `PMID:18029012`**:
  - `SynGO` attached `PMID:18029012` (Linde et al. 2008 *Cell Calcium*) with `IDA`, `IMP`, and `NAS` evidence codes to `GO:1905056` (`P-type calcium transporter activity involved in regulation of presynaptic cytosolic calcium ion concentration`), `GO:0098978` (`glutamatergic synapse`), and `GO:0098982` (`GABA-ergic synapse`).
  - Inspection of `PMID:18029012` shows that every experiment in that paper used yeast two-hybrid, recombinant GST-PMCA1/PMCA3 pull-downs, HeLa co-immunoprecipitation, and heterologous CHO cell aequorin `Ca2+` transients — **no neurons, synapses, glutamatergic terminals, GABAergic terminals, or presynaptic compartments were assayed in `PMID:18029012`**.
  - Accordingly:
    1. All three `GO:1905056` rows (`IDA`, `IMP`, `NAS` `PMID:18029012`) are `MODIFY`ed to plain `GO:0005388` (`P-type calcium transporter activity`), which `PMID:18029012` genuinely assays in CHO cells, with `decomposed_into: {context_dropped: true}` and `review.source_defects` (`WRONG_TERM`, `cause: CONTEXT_NOT_ASSAYED`, `resource: SYNGO`, `requested_change: REPOINT` -> `GO:0005388`).
    2. All four `GO:0098978` (`glutamatergic synapse`) rows and all four `GO:0098982` (`GABA-ergic synapse`) rows (`IDA`/`IMP`/`NAS` `PMID:18029012` + `ARBA` `IEA`) are marked `UNDECIDED` (matching `ATP2B2`), with `review.source_defects` (`WRONG_REFERENCE`, `resource: SYNGO`, `requested_change: CHECK`) on the `PMID:18029012` rows, because `PMID:18029012` contains no synaptic localization experiments (even though rat PMCA3 does localize to excitatory parallel-fiber terminals in other literature, `PMID:22912398`).
- **14-3-3 & transporter refinements (`MODIFY`)**:
  - Both `GO:0005515` IPI rows from `PMID:18029012` (`UniProtKB:P62258` `YWHAE` and `UniProtKB:P63104` `YWHAZ`) -> `MODIFY` to `GO:0071889` (`14-3-3 protein binding`).
  - `GO:0015085` (`calcium ion transmembrane transporter activity`, IDA `PMID:18029012`) -> `MODIFY` to `GO:0005388`.
  - Added conservative `NEW` `GO:0005516` (`calmodulin binding`, `enables`), supported by `PMID:22912398` (`G1107D` CaM-binding domain characterization) and `PMID:25953895`.
- **Core vs non-core**:
  - `ACCEPT`: `GO:0005388` (4 rows), `GO:0005524`, `GO:0016887`, `GO:0005886` (7 rows), `GO:0051480` (3 rows), `GO:0070588`, `GO:1990034` (3 IDA rows: `PMID:18029012`, `PMID:22912398`, `PMID:25953895`).
  - `TOO_GENERAL`: `GO:0000166` (`nucleotide binding`), `GO:0016020` (`membrane`), `GO:0034220` (`monoatomic ion transmembrane transport`).
  - `KEEP_AS_NON_CORE`: `GO:0042734` (`presynaptic membrane`, IEA + ISS `Q64568`), `GO:0098688` (`parallel fiber to Purkinje cell synapse`, ISS `Q64568`), `GO:1990032` (`parallel fiber`, ISS `Q64568`), `GO:0099509` (`regulation of presynaptic cytosolic calcium ion concentration`, IEA — biologically valid in cerebellar parallel-fiber terminals per `PMID:22912398`, though non-core given adrenal/choroid-plexus roles), `GO:1903561` (`extracellular vesicle`, HDA `PMID:24769233`), and `GO:1903779` (`regulation of cardiac conduction`, IEA + Reactome TAS).

### 4. External provider audit (`ATP2B3-deep-research-affinage.md`)
- Audited `https://affinage.wi.mit.edu/api/gene/ATP2B3`: accurate coverage of somatic APA TM4 indels (`PMID:23416519`, `PMID:27035656`) and 14-3-3 inhibition (`PMID:18029012`), **but two defects logged in `reference_review.source_defects`**:
  1. `WRONG_TERM` in `molecular_activity`: grounds MF only to generic root/upper terms (`GO:0140657`, `GO:0005215`, `GO:0016787`) rather than `GO:0005388` (`P-type calcium transporter activity`).
  2. `DROPPED_CONTENT`: omits the landmark X-linked congenital cerebellar ataxia discovery paper (`PMID:22912398`, Zanni et al. 2012 *PNAS*, `p.Gly1107Asp` in the CaMBD) and obligatory `NPTN`/`BSG` subunit requirement.
