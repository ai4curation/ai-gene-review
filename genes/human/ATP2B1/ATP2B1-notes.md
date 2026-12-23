# Curation Notes — human `ATP2B1` (`UniProtKB:P20020`, `PANTHER:PTHR24093:SF245`)

## 2026-12-14 — Initial `PANTHER:PTHR24093` clade-spanning curation (`COMPLETE`)

### 1. Gene identity, phylogenetic placement, and conserved catalytic/regulatory motifs
- **Gene / accession**: Human `ATP2B1` (`HGNC:814`, `UniProtKB:P20020`, canonical isoform D `P20020-1` = 1220 aa; PMCA1b `P20020-3` = 1220 aa / 1182-1220 C-tail splice difference).
- **PANTHER 19.0 placement**: Leaf `PTN002515593` in subfamily `PTHR24093:SF245` (*PLASMA MEMBRANE CALCIUM-TRANSPORTING ATPASE 1*), within the jawed-vertebrate 4-paralog radiation node `PTN007772950` (`ATP2B1`–`ATP2B4`), metazoan C-terminal-CaMBD P2B pump clade `PTN001184744`/`PTN001184751`, eukaryotic P2B clade `PTN000643814`, and root `PTHR24093` node `PTN000642960`.
- **Conserved native-sequence motifs** (from `interpro/panther/PTHR24093/PTHR24093-bioinformatics/RESULTS.md`, 1-based Met1-inclusive on canonical `P20020` 1220 aa, cross-verified against cryo-EM structure `PMID:30190470` PDB `6A69`):
  - Actuator (A-domain) dephosphorylation loop: `244-TGES-247` (`Glu246`).
  - TM4 high-affinity single `Ca2+` Site II ligand: `432-PEGLP-436` (`Glu433`; `PMID:30190470` Fig. 4b confirms `E433` in TM4 plus `N891` and `D895` in TM6 form the single `1 Ca2+ : 1 ATP` binding site II, whereas SERCA Site I acidic residues `E771`/`E908` are replaced by neutral `Ala866` in TM5 and `Gln983` in TM8).
  - P-domain transient aspartyl-phosphate catalytic nucleophile: `475-DKTGTLT-481` (`Asp475`).
  - P-domain `Mg2+`/phosphoryl-transfer loop: `795-TGDGTND-801` (`Asp797`, `Asp801`).
  - TM6 `Ca2+` Site II ligands: `889-WVNLIMD-895` (`Asn891`, `Asp895`).
  - C-terminal autoinhibitory calmodulin-binding domain (`CaMBD`) anchor: `Trp1107` (`1107-WFRGLNR-1113`; `PMID:1332771`).
  - Canonical C-terminal class-I PDZ-binding motif: `1217-ETSL-1220` (`ETSL`).

### 2. Core molecular mechanism, obligate heteromeric assembly, and physiological roles
- **Obligate heteromeric complex with neuroplastin (`NPTN`) or basigin (`BSG`)**: Cryo-EM determination of human `PMCA1d` in complex with `NPTN` at 4.1 Å (`PMID:30190470`, PDB `6A69`) demonstrated that the single transmembrane helix of `NPTN` (or `BSG`, sharing invariant contact residues) packs against `TM10` and the `TM8-9` linker of `ATP2B1`. Detergent dissociation of `NPTN`/`BSG` yields folded monomeric `hPMCA1` that is completely devoid of ATPase activity (`Km ~519.5 µM`, `Vmax ~325.5 nmol mg^-1 min^-1` for intact `hPMCA1-NPTN`; `PMID:30190470`).
- **Autoinhibition and regulation**: In resting low-`Ca2+` conditions, the cytosolic C-terminal tail folds back against the A and N/P catalytic domains to autoinhibit the pump; binding of `Ca2+`/calmodulin (`PMID:1332771`) or acidic phospholipids relieves autoinhibition. Alternative splicing at site C (`1a`, `1c`, `1d`) inserts histidine-rich exons between CaMBD subdomains A and B, conferring pH-sensitive calmodulin affinity (`PMID:1332771`). Phosphorylation-independent binding of `14-3-3epsilon` (`YWHAE`) inhibits `ATP2B1` `Ca2+`-extrusion capacity (`PMID:18029012`).
- **Housekeeping essentiality and tissue physiology**:
  - Unlike `Atp2b2`, `Atp2b3`, or `Atp2b4`, homozygous `Atp2b1` knockout in mice causes early pre-/peri-implantation embryonic lethality (`PMID:15178683`), establishing PMCA1 as the essential ubiquitous housekeeping plasma-membrane `Ca2+` pump (`PMID:8396145`).
  - **Neurodevelopment**: Heterozygous *de novo* missense and truncating variants (and biallelic hypomorphic variants) in human `ATP2B1` impair plasma-membrane trafficking and `Ca2+` export capacity, causing a monogenic neurodevelopmental disorder (`PMID:35358416`).
  - **Transcellular epithelial `Ca2+` absorption & bone mineralization**: PMCA1b localizes to the basolateral plasma membrane via a C-tail `Leu-Ile` sorting motif (`PMID:16803870`); enterocyte-specific `Atp2b1` deletion abolishes 1,25-dihydroxyvitamin D3-stimulated active intestinal `Ca2+` transport and reduces femoral/whole-body bone mineral density (`PMID:26392310`).
  - **Vascular smooth muscle tone & blood pressure**: Vascular smooth muscle-specific `Atp2b1` knockout elevates basal and phenylephrine-stimulated cytosolic `[Ca2+]`, increases vasoconstriction, and causes systemic hypertension (`PMID:22311909`), concordant with human hypertension GWAS loci at `ATP2B1`.
  - **Lymphocyte homeostasis**: PMCA1 is the sole PMCA isoform expressed in naive B cells and is required for B-cell `Ca2+` clearance and development (`PMID:33098669`).

### 3. Key annotation review decisions (`80` GOA rows)
- **Core MF/BP/CC (`ACCEPT`)**:
  - `GO:0005388` (`P-type calcium transporter activity`, 4 rows: IBA `PTN000643812`, IEA, TAS `PMID:8396145`, TAS `Reactome:R-HSA-418309`), `GO:0005524` (`ATP binding`, IEA), `GO:0016887` (`ATP hydrolysis activity`, IDA `PMID:30190470` + IEA).
  - `GO:0005886` (`plasma membrane`, 7 rows) and `GO:0016323` (`basolateral plasma membrane`, IEA + ISS, supported by `PMID:16803870` and `PMID:26392310`).
  - `GO:1990034` (`calcium ion export across plasma membrane`, IDA `PMID:18029012`), `GO:0070588` (`calcium ion transmembrane transport`, IEA), `GO:0051480` (`regulation of cytosolic calcium ion concentration`, IBA `PTN001184751` + IDA `PMID:18029012` + IEA), `GO:0051481` (`negative regulation of cytosolic calcium ion concentration`, IEA + IMP `PMID:29104511` + ISS), and `GO:0006874` (`intracellular calcium ion homeostasis`, IEA).
- **Refinements (`MODIFY`) & bare protein-binding cleanup (`protein_binding_policy`)**:
  - `GO:0015085` (`calcium ion transmembrane transporter activity`, IDA `PMID:18029012`) -> `MODIFY` to `GO:0005388` (`P-type calcium transporter activity`).
  - `GO:0005515` (`PMID:18029012`, `UniProtKB:P62258` `YWHAE`) -> `MODIFY` to `GO:0071889` (`14-3-3 protein binding`).
  - `GO:0005515` (`PMID:30190470`, `UniProtKB:Q9Y639` `NPTN`) -> `MODIFY` to `GO:0046982` (`protein heterodimerization activity`).
  - Remaining 24 bare `GO:0005515` IPI rows (`PMID:36115835` 21 high-throughput C-terminal PBM fragmentomic PDZome rows, `PMID:30126976` phage-display `SCRIB` row, `PMID:22084111` and `PMID:40355756` `SLC35G1`/POST interactome rows) -> `REMOVE` per `protein_binding_policy` as uninformative bare protein-binding rows from high-throughput peptide/proteomic screens without specific MF catalytic/regulatory characterization in-text.
  - Added conservative `NEW` `GO:0005516` (`calmodulin binding`, `enables`) supported by direct biochemical characterization of calmodulin binding to human PMCA1a–d C-terminal domains (`PMID:1332771`).
- **Broad terms (`TOO_GENERAL`)**: `GO:0000166` (`nucleotide binding`), `GO:0016020` (`membrane`), `GO:0034220` (`monoatomic ion transmembrane transport`).
- **Context / downstream pleiotropy**:
  - `KEEP_AS_NON_CORE`: `GO:0003056` (`regulation of vascular associated smooth muscle contraction`), `GO:0008217` (`regulation of blood pressure`, `PMID:22311909`), `GO:0030501` (`positive regulation of bone mineralization`, `PMID:26392310`), `GO:1903779` (`regulation of cardiac conduction`), and specialized synaptic/vesicle localizations (`GO:0001772`, `GO:0030672`, `GO:0042734`, `GO:0045202`, `GO:0070062`, `GO:0098684`, `GO:0098978`).
  - `MARK_AS_OVER_ANNOTATED`: `GO:1900076` (`regulation of cellular response to insulin stimulus`, IMP `PMID:29104511` — indirect downstream effect of elevated cytosolic `Ca2+` activating `Ca2+`/calmodulin/eNOS/Akt upon `ATP2B1` siRNA knockdown in HUVECs), `GO:0001818` (`negative regulation of cytokine production` — indirect downstream consequence of T-cell `Ca2+` overload), and `GO:0051928` (`positive regulation of calcium ion transport` — conflates PMCA1's own transcellular `Ca2+` pump flux with positive regulation of a separate transporter).

### 4. External provider audit (`ATP2B1-deep-research-affinage.md`)
- Audited `https://affinage.wi.mit.edu/api/gene/ATP2B1`: strong citation-anchored physiological synthesis across mouse conditional KOs and human neurodevelopmental variants, **but three mechanism-profile defects logged in `reference_review.source_defects`**:
  1. `WRONG_TERM` in `localization`: asserts `GO:0005829` (`cytosol`) for a 10-TM integral plasma-membrane pump, conflating pathogenic missense mutant cytoplasmic mislocalization (`PMID:35358416`, `PMID:41853798`) with wild-type localization.
  2. `WRONG_TERM` / overly generic MF grounding in `molecular_activity`: lists root/high-level `GO:0140657`, `GO:0005215`, `GO:0016787` instead of `GO:0005388` (`P-type calcium transporter activity`).
  3. `DROPPED_CONTENT` in `partners`/`complexes`: omits the obligatory heteromeric subunits `NPTN` (neuroplastin) and `BSG` (basigin) and the human `PMCA1`–`NPTN` cryo-EM structure (`PMID:30190470`).
