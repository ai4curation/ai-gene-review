# Manual ROB1 literature sweep

Provider deep research through Perplexity was unavailable for this review, so
this file records the manual replacement sweep for the publication-backed
UniProt `FUNCTION`, `INDUCTION` and `DISRUPTION PHENOTYPE` comments in the
ROB1 flat file.

## Biofilm and microcolony regulation

- **Nobile et al. 2012, PMID:22265407** named `ROB1` for Regulator Of
  Biofilms, identified the rob1/rob1 mutant in a deletion screen for
  biofilm-defective C. albicans transcriptional regulators, rescued the in vitro
  biofilm defect by ROB1 addback, assayed rat venous-catheter and denture
  biofilm models, and combined ChIP-chip with mutant expression profiling to
  show that Rob1 both activates and represses direct biofilm targets.
- **Lin et al. 2013, PMID:23637598** independently tested the Nobile biofilm
  transcription-factor set and found that rob1/rob1 was defective in both
  conventional and pheromone-stimulated biofilm formation.
- **Glazier et al. 2017, PMID:28793308** used single and double heterozygous
  mutants of the Nobile biofilm transcription-factor network to show that the
  network is gene-dosage sensitive and that ROB1 expression depends on
  auto-regulation plus cooperative interactions with other network
  transcription factors.
- **McCall et al. 2018, PMID:30252918** identified Rob1, Ndt80, Sfl1 and Sfl2
  as C. albicans microcolony regulators. rob1 deletion produced very small
  microcolonies under flow and completely blocked microcolony formation in
  static or TR146 epithelial-cell assays.

## Infection, filamentation and CAPE response

- **Xu et al. 2015, PMID:25693184** profiled C. albicans transcription-factor
  expression during disseminated mouse infection and found that ROB1 deletion
  reduced fungal proliferation in kidneys.
- **Wakade et al. 2023, PMID:36847358** constructed a clean rob1 deletion
  mutant and used mouse-ear intravital imaging to place Rob1 with Efg1 and Brg1
  as a core positive regulator of filament initiation in infected mammalian
  tissue.
- **de Barros et al. 2021, PMID:34408988** treated mature C. albicans biofilms
  with caffeic acid phenethyl ester and measured down-regulation of several
  biofilm-associated transcription-factor genes, including ROB1. Because CAPE
  has broad anti-biofilm effects, the expression result is supporting breadth
  for UniProt's CAPE-regulation note rather than direct evidence for a GO row.

## GO implications

- `GO:0000981`, `GO:0044011` and `GO:1900231` can cite the UniProt
  publication-backed `FUNCTION` and `DISRUPTION PHENOTYPE` comments as curated
  summaries of the Nobile and Lin biofilm evidence.
- The McCall epithelial-cell microcolony assay supports adding the
  host-surface biofilm branch as `GO:1900230 positive regulation of
  single-species biofilm formation in or on host organism`, distinct from the
  existing conventional-biofilm rows under the inanimate-substrate branch.
- The Xu and de Barros papers support UniProt comments about mammalian
  infection, proliferation and CAPE-regulated expression but do not by
  themselves warrant new GO rows for ROB1.
