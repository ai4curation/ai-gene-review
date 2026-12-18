# ART1 (UniProtKB:P52961) Curation Notes

## Identity and Evolutionary Placement
- **Gene / Protein**: Human `ART1` (`HGNC:723`, `UniProtKB:P52961`, sequence version `2`, 327 aa; CD296 / ARTC1).
- **Family**: `PANTHER:PTHR10339` (`PANTHER:PTHR10339:SF19`, *GPI-LINKED NAD(P)(+)--ARGININE ADP-RIBOSYLTRANSFERASE 1*).
- **Active-site architecture**: Canonical cholera-toxin-like `R-S-E` (`Arg179` — `Ser202` in the `S-x-S` (`202-SAS-204`) motif — `Glu238-Glu239-Glu240` in the `238-EEE-240` `EXE` ARTT loop) mono-ADP-ribosyltransferase (`EC 2.4.2.31`), synthesized with an N-terminal signal peptide (`aa 1-22`) and a C-terminal GPI-anchor propeptide (`aa 296-327`, GPI attachment at `Ser295`) [PMID:7947688, PMID:12070318, PMID:20106667, PMID:37381178].
- **Anchor role in `PTHR10339-review.yaml`**: `UniProtKB:P52961` (`sv=2`) serves as the sequence-verified residue-site anchor for the four `R-S-E` active-site positions (`Arg179`, `Ser202`, `Glu238`, `Glu240`). Simultaneous `E238G/E240G` substitution (`hARTC1-ED`) completely abolishes human `ART1` mono-ADP-ribosyltransferase activity in vitro and in human `AC16` cardiomyocytes [PMID:37381178].

## Biochemical Function, Compartments, and Physiological Substrates
1. **Cell-surface / ectodomain arginine mono-ADP-ribosylation**:
   - Cloned from human skeletal muscle cDNA (`PMID:7947688`), where myotube-specific transcription is driven cooperatively by myogenin and MEF-2 binding to proximal E-box and A/T-rich promoter elements (`PMID:18939989`).
   - On differentiated skeletal and cardiac muscle cells (characterized directly on murine C2C12 myotubes and skeletal/heart muscle in `PMID:8244957`, `PMID:18939989`, `PMID:30110646`), mammalian `ART1` mono-ADP-ribosylates extracellular arginine side chains of cell-surface integrin alpha-7 (`ITGA7`, `UniProtKB:Q13683`) and numerous extracellular/transmembrane proteins.
   - On human airway epithelial cells, `ART1` mono-ADP-ribosylates human neutrophil peptide-1 (`DEFA1` / HNP-1) primarily at `Arg14` (and secondarily `Arg24`), attenuating antimicrobial and cytotoxic activity while preserving T-cell chemotaxis and enhancing IL-8 induction; mono- and di-ADP-ribosylated HNP-1 accumulates in bronchoalveolar lavage fluid of patients with asthma, idiopathic pulmonary fibrosis, and smoking history (`PMID:12060767`, `PMID:16627471`, `Reactome:R-HSA-1972385`).
   - On human non-small cell lung cancer (`NSCLC`) tumor membranes, `ART1` expression is associated with selective reduction of infiltrating `P2X7R+` (`P2RX7`) CD8+ T cells, and blocking mAb `22C12` inhibits human `ART1` catalysis (`PMID:35294260`); note that in `PMID:35294260` Figure 4, direct in vitro T-cell eNAD+ labeling and NAD+-induced cell death (`NICD`) were assayed with recombinant murine `ART1` (`rART1`) on murine lung T cells rather than site-level mapping on human `P2X7R`.
2. **Endoplasmic / sarcoplasmic reticulum pool**:
   - In addition to its canonical GPI-anchored plasma-membrane / cell-surface pool, human `ART1` localizes to the endoplasmic reticulum (`GO:0005783`) and sarcoplasmic reticulum membrane (`GO:0033017`), where ER stress activates `ART1`-mediated mono-ADP-ribosylation of luminal chaperone `HSPA5` (`GRP78`/`BiP`), coinciding with translational attenuation (`PMID:25292337`).
   - In human `AC16` cardiomyocytes, `ART1` interacts with and is stabilized by pseudoenzyme `ART3` (`Q13508`) and mono-ADP-ribosylates ER membrane tether `VAPB` at `Arg50` to regulate intracellular calcium homeostasis (`PMID:37381178`).
3. **Caution on UniProt `CC:FUNCTION` (`PMID:21901419`)**:
   - UniProt `P52961` `CC:FUNCTION` states only *"Has ADP-ribosyltransferase activity toward GLP1R"* based on `PMID:21901419`, which incubated a synthetic peptide corresponding to the cytosolic third intracellular loop (`IC3`, `Arg348`/`Cys341`) of `GLP1R` with crude membrane preparations in vitro—a compartmentally unphysiological pairing for a luminally/extracellularly oriented GPI-anchored enzyme, while omitting `DEFA1`, `ITGA7`, `P2RX7`, `HSPA5`, and `VAPB`.

## GOA Annotation Review Decisions
- **`GO:0003950` (`NAD+ poly-ADP-ribosyltransferase activity`, `IBA` `GO_REF:0000033` and `IEA` `GO_REF:0000107`)**: **`MODIFY`** -> `GO:0106274` (`NAD+-protein-arginine ADP-ribosyltransferase activity`). Human `ART1` transfers single ADP-ribose units onto guanidino-arginine groups (`EC 2.4.2.31`), not poly(ADP-ribose) chains (`EC 2.4.2.30`); both rows inherit a legacy MGI `GO:0003950` mis-annotation on mouse `Art1` (`MGI:107511` / `Q60935`) via PAINT (`PTN001619882`) and Ensembl Compara.
- **`GO:0106274` (`NAD+-protein-arginine ADP-ribosyltransferase activity`, `IEA` `GO_REF:0000120` and `TAS` `Reactome:R-HSA-1972385`)**: **`ACCEPT`**. Core enzymatic function directly demonstrated on purified human `ART1`.
- **`GO:0005886` (`plasma membrane`, `TAS` `Reactome:R-HSA-1972385`), `GO:0009986` (`cell surface`, `IEA` `GO_REF:0000107`), `GO:0033017` (`sarcoplasmic reticulum membrane`, `IEA` `GO_REF:0000044`)**: **`ACCEPT`**.
- **`GO:0016020` (`membrane`, `IEA` `GO_REF:0000107`)**: **`TOO_GENERAL`** (entailed by accepted `GO:0005886` and `GO:0033017`).
- **Proposed `NEW` annotations**: `GO:0005783` (`endoplasmic reticulum`, `IDA`, `PMID:25292337`) per root organelle policy (`projects/ORGANELLES.md`) and `GO:0009897` (`external side of plasma membrane`, `IDA`, `PMID:12060767`).

## Audit of `ART1-deep-research-affinage.md`
- **Metadata**: `uniprot_accession: P52961` (correct), `faith_pct: 85.71`, 22 citations (including bioRxiv token `PMID:36945646`, which is an indexed PubMed preprint record rather than a malformed `PMID:bio_...` string, not cited here).
- **Substantive defects (`source_defects` on `AFFINAGE`)**:
  1. **`molecular_activity` (`WRONG_STATEMENT`)**: Asserts `GO:0140098 catalytic activity, acting on RNA`; `ART1` has no RNA-modifying activity whatsoever.
  2. **`Current model (mechanistic narrative)` (`WRONG_STATEMENT`, `cause: ORTHOLOG_TRANSFER_AS_EXPERIMENTAL`)**: Attributes rodent `ART2.2` (`Art2b`) lipid-raft substrate gating (`PMID:15657180`) and T-cell metalloprotease ectodomain shedding (`PMID:11035085`) directly to human `ART1`; 11 of Affinage's 22 cited papers actually study rodent `Art2a`/`Art2b` (which is a pseudogene `ART2P` in humans). None of Affinage's coarse `goslim_generic` terms were imported.
