# Curation Notes for Mouse Arnt2 (UniProtKB:Q61324, PANTHER:PTHR23042:SF6)

## 1. Gene & Protein Identity
- **MGI / gene symbol**: `Arnt2` (`MGI:107188`)
- **UniProtKB**: `Q61324` (`712 aa`, sequence version `2`), murine ortholog of human `ARNT2` (`Q9HBZ2`) in `PANTHER:PTHR23042:SF6`.
- **Domain architecture**: Conserved N-terminal `bHLH` domain (`56-109`, carrying `68-HSEIERRRR-76` DNA-contacting residues `H68`/`E72`/`R76`), `PAS-A` (`134-205`), `PAS-B` (`324-394`), `PAC` (`399-442`), and C-terminal transactivation region.

## 2. Core Biological Function & In Vivo Genetics
- **Obligate neuronal/neuroendocrine class II bHLH-PAS heterodimerization partner**:
  1. **`Sim1:Arnt2` in hypothalamic neuroendocrine differentiation**: `Arnt2-/-` mice die perinatally with hypocellular paraventricular (`PVN`) and supraoptic (`SON`) hypothalamic nuclei and complete loss of arginine vasopressin, oxytocin, CRH, and somatostatin neurosecretory neurons, phenocopying `Sim1-/-` mice ([PMID:10640708]; [PMID:11318878]; [PMID:11381139]). Hypomorphic `Arnt2` (`R74C`) impairs `SIM1:ARNT2` transactivation and causes hyperphagic obesity ([PMID:30563851]).
  2. **`Npas4:Arnt2` in activity-dependent neuronal transcription**: `Arnt2` heterodimerizes with neuronal `Npas4` (`NXF`) to bind target promoters/enhancers (`Drebrin`, `Bdnf`, `Npas4`) and activate Pol II transcription ([PMID:14701734]; [PMID:27782878]; [PMID:36343253]).
  3. **`Hif1a:Arnt2` in neuronal hypoxia signaling**: Cultured `Arnt2-/-` neurons exhibit reduced hypoxic induction of `HIF-1` target genes, and `Arnt2` rescues `HRE`-driven transcription in `Arnt`-deficient cells ([PMID:10873592]; [PMID:11381139]; [PMID:17023418]).
- **Refutation of physiological AHR/xenobiotic function in mouse**:
  - Hirose et al. 1996 ([PMID:8657146]) initially observed `Arnt2-AhR` `XRE` binding upon high overexpression in `Hepa-1 c4` cells, generating legacy `GO:0017162` (`obsolete aryl hydrocarbon receptor binding`, `IPI`). However, the same group's definitive follow-up ([PMID:17023418]), independent cellular studies ([PMID:18096572]), and `Arnt2`-deficient mouse hematopoietic chimera experiments ([PMID:12215665]) demonstrated that endogenous murine `Arnt2` is practically incapable of interacting productively with ligand-activated `AhR` to induce `Cyp1a1` or mediate `TCDD` toxicity in vivo.
  - Furthermore, Aitola & Pelto-Huikko 2003 ([PMID:12502753]) is purely an developmental mRNA in situ hybridization study that never assays xenobiotics or signal transduction. Thus `GO:0034751` (`IBA`), `GO:0017162` (`IPI` `PMID:8657146`), `GO:0009410` (`TAS` `PMID:12502753`), and `GO:0009636` (`TAS` `PMID:12502753`) are all **`REMOVE`**, and `GO:0007165` (`signal transduction`, `NAS` `PMID:12502753`) is **`MARK_AS_OVER_ANNOTATED`**.
  - All three `GO:0005515` (`protein binding`, `IPI` `PMID:27782878`) rows have `with/from` `Sim1` (`Q61045`) and `Npas4` (`Q8BGD7`) from co-IP interface mutagenesis of bHLH-PAS heterodimers and are refined via **`MODIFY`** to `GO:0046982` (`protein heterodimerization activity`).

## 3. Source Defect Audit (`Arnt2-uniprot.txt`)
- `UniProtKB:Q61324` propagates two `WRONG_STATEMENT` lines from `Q9HBZ2`: `CC:FUNCTION` `"Specifically recognizes the xenobiotic response element (XRE)."` and `CC:SUBUNIT` `"Heterodimer with the aryl hydrocarbon receptor (AHR) or the SIM1 protein (By similarity)."` Recorded in `references[].reference_review.source_defects`.
