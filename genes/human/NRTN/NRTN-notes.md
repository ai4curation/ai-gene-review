# NRTN (Human, `UniProtKB:Q99748`) — Curation Notes

## 1. Gene & Protein Identity
- **HGNC symbol**: `NRTN` (`HGNC:8007`; common literature alias `NTN`, neurturin)
- **UniProtKB**: `Q99748` (`NRTN_HUMAN`, 197 aa, sequence version `1`, chromosome `19p13.3` [PMID:9286710])
- **PANTHER subfamily**: `PANTHER:PTHR12173:SF3` (*NEURTURIN*, clade node `PANTHER:PTN002638377`)
- **Precursor processing & disulfide architecture** (`NRTN-uniprot.txt`, `PDB:5NMZ`, `PDB:5MR4`, `PDB:6Q2O`, `PDB:6Q2R`):
  - Signal peptide: `1..19`; propeptide: `20..95` (cleaved after the conserved RXXR proprotein-convertase motif `92-RRAR-95`); mature secreted chain: `96..197` (102 aa).
  - Intramolecular cystine-knot disulfides: `Cys103-Cys165`, `Cys130-Cys194`, `Cys134-Cys196` (homologous to `Cys118-Cys179`, `Cys145-Cys208`, `Cys149-Cys210` in human GDNF `P39905`).
  - Interchain homodimer disulfide: `Cys164-Cys164` across the antiparallel homodimer heel interface, reinforced by buried bidentate salt-bridge interactions of `Arg166` with the opposite monomer C-terminus [PMID:29414779].

## 2. Receptor Signaling, Structural Complexes, & Heparan Sulfate Binding
- **Discovery & trophic specificity**:
  - Kotzbauer et al. 1996 [PMID:8945474] purified neurturin from CHO cell-conditioned medium as a survival factor for cultured sympathetic, nodose, and dorsal root ganglion sensory neurons that activates the MAPK signaling cascade (`GO:0043410`) and shares ~42% mature-domain identity with GDNF.
  - Heuckeroth et al. 1999 [PMID:10069332] generated `Nrtn-/-` mice, demonstrating that NRTN is essential in vivo for postganglionic parasympathetic neuron maintenance and target innervation (lacrimal and submandibular salivary glands), enteric myenteric plexus fiber density and gastrointestinal motility, and `Gfra2`-expressing trigeminal and dorsal root ganglion sensory neurons—while `Nrtn-/-` mice are viable and fertile with **normal metanephric kidneys** (unlike `Gdnf-/-` mice).
- **2:2:2 and 4:4:4 `NRTN/GFRA2/RET` signaling complexes & GO-CAM alignment**:
  - Production GO-CAM `gomodel:65c57c3400001964` (*The NRTN-GFRA2 signaling pathway (Human)*, `gocams/65c57c3400001964/65c57c3400001964-src.yaml`) models `UniProtKB:Q99748` enabling `GO:0008083` (`growth factor activity`) in `GO:0005576` (`extracellular region`) as part of `GO:0035860` (`glial cell-derived neurotrophic factor receptor signaling pathway`), directly activating `GFRA2` (`UniProtKB:O00451`, `GO:0016167`) upstream of `RET` (`UniProtKB:P07949`, `GO:0004714`).
  - Sandmark et al. 2018 [PMID:29414779] solved crystal structures of mature human NRTN (`PDB:5NMZ`, 1.6 Å) and NRTN bound to full-length three-domain `GFRA2` (`PDB:5MR4`, 2.4 Å), showing that NRTN finger loops engage `GFRA2` domain D2 (`Glu123` and `Tyr183` are required for RET-MAPK activation) while `GFRA2` domain D1 points away from NRTN.
  - Li et al. 2019 [PMID:31535977] solved cryo-EM structures of the 2:2:2 `NRTN/GFRA2/RET` ternary complex (`PDB:6Q2O`, 3.4 Å) and a staggered 4:4:4 tetrameric assembly (`PDB:6Q2R`, 4.3 Å) mediated by a secondary interface between NRTN (`Arg101`, `Arg106`, `Glu107`, `Arg128`, `Arg155`) and the `RET` CLD4-CRD elbow; `R101E/R155E` selectively abolishes the 4:4:4 tetramer and accelerates clathrin-mediated `RET` endocytosis.
  - Despite possessing a distant TGF-beta-like cystine-knot scaffold (`IPR001839`), NRTN does **not** bind or signal via canonical serine/threonine `TGFBR1`/`TGFBR2`-`SMAD` receptors.
- **Heparan sulfate & syndecan-3 (`SDC3`) cofactor interaction**:
  - Sandmark et al. 2018 [PMID:29414779] resolved three bound sulfate ions in the basic intermonomer cleft of NRTN coordinated by `Arg149`, `Arg158`, `Arg160`, and `Gln162`; triple substitutions `R158A/R160A/Q162A` and `R149A/R152A/R158A` abolish heparin-Sepharose binding (`GO:1904399`) while preserving in vitro `GFRA2-RET` signaling and markedly increasing systemic pharmacokinetic exposure in vivo.
  - Bespalov et al. 2011 [PMID:21200028] showed that matrix-immobilized NRTN binds heparan sulfate chains of transmembrane syndecan-3 (`SDC3`) with high affinity to trigger RET-independent Src-family kinase activation and cell spreading.
- **Isoform-specific mitochondrial STAT3 branch**:
  - Zhou & Too 2013 [PMID:23872421] demonstrated that NRTN signals via `GFRalpha2c` and `RET9` splice isoforms to induce Ser727 (but not Tyr705) phosphorylation of mitochondrially localized `STAT3` to promote neurite outgrowth (`GO:0097696` kept as `KEEP_AS_NON_CORE`).

## 3. Audit of `NRTN-deep-research-affinage.md`
- **Overall quality**: `LOW_QUALITY` (`relevance: HIGH`, `correctness: LOW_QUALITY`).
- **Strengths**: Accurately summarizes the cryo-EM 2:2:2 and 4:4:4 `NRTN/GFRA2/RET` structures (`PMID:31535977`, `PMID:31392261`), the `NRTN-GFRA2` crystal structure and heparan sulfate site (`PMID:29414779`), `GFRalpha2c/RET9` Ser727-STAT3 signaling (`PMID:23872421`), and parasympathetic phenotypes in lacrimal (`PMID:14507865`), cardiac (`PMID:19176599`), and pelvic (`PMID:10770848`) ganglia.
- **Defects recorded in `source_defects` (`resource: AFFINAGE`, `record: https://affinage.wi.mit.edu/api/gene/NRTN`)**:
  1. `MISSING_STATEMENT` on `slot: Current model`: Omits **Kotzbauer et al. 1996 (`PMID:8945474`)**, the foundational Nature discovery paper that purified and cloned neurturin, **Heuckeroth et al. 1999 (`PMID:10069332`)**, the foundational `Nrtn-/-` knockout paper defining enteric myenteric plexus and parasympathetic deficits with normal kidneys, and **Bespalov et al. 2011 (`PMID:21200028`)** establishing `SDC3` as a heparan sulfate receptor for immobilized NRTN.
  2. `WRONG_STATEMENT` on `slot: molecular_activity`: Emits `- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity, GO:0008289 lipid binding`. Both `GO:0060089` (`molecular transducer activity`, which belongs to transmembrane receptors such as `RET`) and **`GO:0008289` (`lipid binding`)** are false for NRTN: NRTN is a secreted protein growth factor (`GO:0008083`) that binds sulfated polysaccharide heparan sulfate glycosaminoglycans (`GO:1904399`) and GPI-anchored protein `GFRA2` (`GO:0030116`), **not** lipids.
  3. `MISSING_STATEMENT` on `slot: dated_findings`: Includes an unindexed preprint row (`| 2025 | Medium | NRTN when injected intramuscularly alongside tetanus neurotoxin fragment (HcT) ... | — | bioRxiv |`) lacking any DOI or identifier.

## 4. Key GOA Annotation Decisions (44 rows)
- `GO:0000165` (`MAPK cascade`, `TAS:PMID:8945474`, `PINC`): `MODIFY` -> `GO:0043410` (`positive regulation of MAPK cascade`) with `PINC` `WRONG_TERM` `source_defects`; extracellular NRTN activates the MAPK cascade via `GFRA2/RET` rather than acting as an intracellular MAPK component.
- `GO:0005102` (`signaling receptor binding`, `TAS:PMID:10829012`, `PINC`): `MODIFY` -> `GO:0030116` (`glial cell-derived neurotrophic factor receptor binding`).
- `GO:0007169` (`cell surface receptor protein tyrosine kinase signaling pathway`, `TAS:PMID:9286710`, `PINC`): `MODIFY` -> `GO:0035860` (`glial cell-derived neurotrophic factor receptor signaling pathway`), as `PMID:9286710` explicitly states that neurturin signals through Ret and a GPI-linked GDNF-family coreceptor.
- `GO:0007399` (`nervous system development`, `IEA` & `TAS:PMID:9286710`): `TOO_GENERAL` (subsumed by `GO:0031175` `neuron projection development`).
- `GO:0001755` (`neural crest cell migration`, `IDA:PMID:15242795`) & `GO:0097696` (`cell surface receptor signaling pathway via STAT`, `IEA:GO_REF:0000107`): `KEEP_AS_NON_CORE`.
- `GO:0008083`, `GO:0030116`, `GO:0030971`, `GO:1904399`, `GO:0035860`, `GO:0031175`, `GO:0005576` (all 23 rows): `ACCEPT`.
