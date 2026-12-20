# Drosophila melanogaster Atg101 (`UniProtKB:Q9VWQ1`, `PANTHER:PTHR13292:SF0`) — Curation Notes

## 1. Identity, Architecture, and Verified Coordinates (`survey_pthr13292.py`)
- **Gene / Accession**: `Atg101` (`FB:FBgn0030960`, `CG7053`), `UniProtKB:Q9VWQ1` (`SV=1`, 218 aa, `0 VAR_SEQ` isoforms).
- **Programmatically Verified Functional Sites on `Q9VWQ1` (`survey_pthr13292.py`)**:
  - Polar HORMA interface core: `His31` (`28-VLFHRCL-34`) and `Asp54` (`52-YTDVDC-57`).
  - Metazoan Pro-interrupted **WF finger**: `Trp110`–`Pro111`–`Phe112` (`107-KNRWPFPQE-115`).
  - αC hydrophobic HORMA-dimerization patch: `Val152`, `Ile153`, `Thr156` (`150-EKVIYITEL-158`).
  - C-terminal segment: `197-SGSAAPSMGNAMKKIIKETLAM-218`.

## 2. GOA Row Accounting & Experimental Synthesis
- `Atg101-goa.tsv` contains **22** data rows across 12 distinct GO terms; all 22 rows map 1:1 to `existing_annotations`.
- **Ecdysozoan fragment-mapped kinase association (`GO:0019901`)**:
  - Unlike vertebrate, fission yeast, and plant orthologs, *Drosophila* `Atg101` was mapped by Hegedűs et al. 2014 (`PMID:24895579`) to bind the N-terminal HORMA domain of `Atg13` (`GO:0019904`, `FB:FBgn0261108`) and to co-immunoprecipitate selectively with kinase-dead `Atg1` and two unstructured middle fragments of `Atg1` (aa `233–360` and `565–725`, with directness undetermined; `GO:0019901`, `FB:FBgn0260945`), mirroring *C. elegans* `epg-9` binding to `UNC-51` (`PMID:22885670`). Both `GO:0019901` (`IBA` + `IPI`) and `GO:0019904` (`IPI`) are `ACCEPT` (and `NEW` `GO:0030674` `protein-macromolecule adaptor activity` captures its overarching complex-bridging role).
  - Note on self-association in `PMID:24895579`: Hegedűs et al. 2014 reported Y2H/pull-down self-association of fly `Atg101`, which predated the 2015 mammalian/yeast HORMA heterodimer crystal structures (`PMID:26236954`, `PMID:26299944`, `PMID:26030876`); FlyBase did not annotate `GO:0042802` to `Q9VWQ1`.
- **Autophagy, Mitophagy, and Developmental Midgut Remodeling**:
  - `GO:0000045` (`IBA`, `NAS` `PMID:22562043`), `GO:0000407` (`IBA`), `GO:1990316` (`IBA`, `IDA` `PMID:24419107`, `IDA` `PMID:24895579`, `NAS` `PMID:22562043`), `GO:0016236` (`macroautophagy`, 4 `IMP` rows: `PMID:24895579`, `PMID:30760524`, `PMID:25882046`, `PMID:22330894`): `ACCEPT`.
  - `GO:0006914` (`IEA`, `IPR012445`): `KEEP_AS_NON_CORE` per the 2026-11-14 maintainer ruling.
  - `GO:0042594` (`response to starvation`, `NAS`, `PMID:22562043`), `GO:0035069` (`larval midgut histolysis`, `IMP`, `PMID:30760524`), `GO:0035096` (`larval midgut cell programmed cell death`, `IMP`, `PMID:25882046`): `KEEP_AS_NON_CORE` — valid physiological/developmental contexts driven by core `Atg1`-complex macroautophagy (`PMID:25882046`, `PMID:30760524`).
  - `GO:0000423` (`mitophagy`, `IGI` `PMID:40801807` with `BNIP3` `FB:FBgn0037007` + `IMP` `PMID:36213625`): `KEEP_AS_NON_CORE` — Taoka et al. 2025 (`PMID:40801807`) generated CRISPR `Atg101 KO` flies (`CG7053`) and demonstrated `Atg101`-dependent autophagic clearance during BNIP3-mediated muscle mitophagy, whereas `Atg101` acts as a general macroautophagy initiation subunit rather than a cargo-selective mitophagy receptor. On the `PMID:36213625` `IMP` row, `source_defects` (`WRONG_GENE_PRODUCT`, `resource: FLYBASE`, `confidence: PROBABLE`) records that Schmid et al. 2022 (`PMID:36213625`) full text never mentions `Atg101` or `CG7053` and explicitly labels its knockdown line `UAS-Atg1-RNAi (16133)`.
  - `GO:0005515` (`IPI` `PMID:14605208` & `PMID:38944040` with `Q9VHR6` `Atg13`): `REMOVE` per `protein_binding_policy` (`GO:0019904` already captures `Atg13` HORMA domain binding).
- **FlyBase MOD description audit (`Atg101-deep-research-flybase.md`)**:
  - Concise summary accurately notes `Atg1` kinase complex membership, `Atg13` stabilization, macroautophagy, mitophagy, and larval midgut histolysis, while omitting `Atg101`'s open-HORMA fold (`PF07855`), conserved WF finger (`107-KNRWPFPQE-115`), and direct HORMA-domain binding to `Atg13` (`GO:0019904`, `PMID:24895579`).
