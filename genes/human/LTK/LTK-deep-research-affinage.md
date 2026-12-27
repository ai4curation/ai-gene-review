---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/LTK
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: P29376
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for LTK (human)

## Current model (mechanistic narrative)

LTK is a receptor tyrosine kinase activated by the secreted ALKAL/FAM150/AUG cytokines, transducing signals that govern cell differentiation, neuronal polarity, secretory proteostasis, and—when constitutively activated—oncogenic transformation [PMID:25331893, PMID:31227593, PMID:34819663]. The full-length human protein is a glycosylated transmembrane receptor with an extracellular ligand-binding domain and an intracellular tyrosine kinase domain that is catalytically active [PMID:1655406, PMID:8427607]. ALKAL2/FAM150B (AUG-α) and ALKAL1/FAM150A (AUG-β) are its activating ligands, the latter binding the LTK extracellular domain with picomolar affinity and stimulating ligand-dependent phosphorylation; AUG-α activates both LTK and ALK while AUG-β is LTK-selective, and the compact augmentor domain is the minimal active unit [PMID:25331893, PMID:26630010, PMID:30061385]. Upon activation, kinase-active LTK recruits PLC-γ1, the p85 subunit of PI3K, GAP, and Raf-1 in a kinase-dependent manner and drives Shc/ERK, PI3K, and JAK/STAT signaling [PMID:8084603, PMID:22347506]. A distinct pool of LTK is retained in the endoplasmic reticulum through dual transmembrane topology and a calnexin complex, and ER-resident LTK phosphorylates Sec12 to promote ER exit site formation and ER-to-Golgi transport, thereby sustaining secretory output [PMID:8995435, PMID:31227593]. Physiologically, LTK is required for iridophore differentiation from neural crest-derived pigment progenitors in zebrafish and axolotl [PMID:29078341, PMID:37107662], and it controls neuronal axon-dendrite polarity and cortical migration by suppressing cell-surface IGF1R/PI3K signaling [PMID:37291945]. Gain-of-function kinase-domain mutations and the CLIP1-LTK fusion constitutively activate the kinase to transform cells and drive cancer, with the fusion conferring sensitivity to the ALK inhibitor lorlatinib and defining clinically relevant resistance mutations [PMID:22347506, PMID:34819663, PMID:38575808].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology, R-HSA-9609507 Protein localization
- **partners:** ALKAL1, ALKAL2, PLCG1, PIK3R1, RAF1, CANX, SEC12, CLIP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | Medium | Mouse ltk uses an upstream non-AUG (CUG) translational initiator and produces a glycoprotein receptor of approximately 69 kDa with a small extracellular domain; it is expressed in pre-B lymphocytes and adult brain neurons (cerebral cortex and hippocampus), with expression lost upon in vitro maturation of pre-B into B cells. | PMID:2357970 | The EMBO journal |
| 1991 | High | Full-length human LTK cDNA encodes a conventional receptor tyrosine kinase with an ATG start codon, secretory signal, 347 amino acid extracellular domain, transmembrane domain, and intracellular kinase domain (~100 kDa); the protein expressed in COS-1 cells is glycosylated and possesses in vitro kinase activity. | PMID:1655406 | The EMBO journal |
| 1993 | Medium | Mice tissue-specifically express four ltk mRNAs: two lymphoid/brain forms using CUG start codons with a short extracellular domain, and two neuroblastoma forms using AUG start codons with larger extracellular domains. At least one of the larger C1300 neuroblastoma Ltk receptors shares endoplasmic reticulum localization with the shorter lymphoid isoform. | PMID:8380920 | Oncogene |
| 1993 | Medium | The human LTK protein (100 kDa) expressed in human placenta and hematopoietic cell lines possesses tyrosine kinase activity as detected by in vitro immune complex kinase assay with anti-LTK monoclonal antibodies. | PMID:8427607 | Biochemical and biophysical research communications |
| 1994 | High | Wild-type human LTK is tyrosine-phosphorylated in vivo and associates with the SH2-containing signaling proteins PLC-γ1, the p85 subunit of PI3-K, and GAP, as well as with the serine/threonine kinase Raf-1. A kinase-dead mutant (K544M) fails to associate with any of these proteins, demonstrating that these interactions depend on LTK kinase activity. | PMID:8084603 | Oncogene |
| 1997 | High | A lymphocyte-specific murine Ltk isoform is retained in the endoplasmic reticulum and exhibits dual Nexo/Ccyt and Ncyt/Cexo transmembrane topology; ER retention correlates with formation of a complex with the chaperone calnexin. Mutants with increased positive charges downstream of the transmembrane segment adopt conventional Nexo/Ccyt orientation and traffic to the cell surface. | PMID:8995435 | The Journal of biological chemistry |
| 1999 | Medium | In transgenic mice with broad LTK overexpression, LTK kinase activation (tyrosine phosphorylation, kinase activity, multimerization) occurs selectively in the heart where LTK localizes to intracellular membranes, presumably the endoplasmic reticulum, leading to cardiac hypertrophy, cardiomyocyte degeneration, and fetal gene reprogramming. | PMID:10445845 | Oncogene |
| 2004 | Medium | A gain-of-function polymorphism in the LTK kinase domain near the YXXM motif (p85 PI3K binding motif) in NZB mice and some SLE patients leads to upregulation of the PI3K pathway and abnormal B1 cell proliferation. | PMID:14695357 | Human molecular genetics |
| 2008 | Medium | Activation of LTK kinase activity via a chimeric CSF1R-LTK receptor (extracellular domain of CSF1R fused to intracellular domain of LTK) is sufficient to promote neurite outgrowth through pathways including PI3K and MAPK. | PMID:18849880 | Neuroreport |
| 2012 | High | LTK mutant F568L (corresponding to ALK F1174L) constitutively activates LTK kinase, transforms hematopoietic cells to cytokine independence, induces anchorage-independent growth, and activates Shc, ERK, and JAK/STAT signaling. LTK R669Q has weaker transforming activity. Wild-type LTK is non-transforming. | PMID:22347506 | PloS one |
| 2014 | High | FAM150A (AUG-β) and FAM150B (AUG-α) are ligands for LTK; FAM150A binds the LTK extracellular domain with high affinity (KD = 28 pM) and stimulates LTK phosphorylation in a ligand-dependent manner. | PMID:25331893 | Proceedings of the National Academy of Sciences of the United States of America |
| 2015 | High | AUG-α (FAM150B) binds and robustly activates both ALK and LTK, whereas AUG-β (FAM150A/ALKAL1) is specific for LTK and only weakly binds ALK. AUG-α stimulates transformation of NIH/3T3 cells expressing ALK and IL-3-independent growth of Ba/F3 cells expressing ALK. | PMID:26630010 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | In zebrafish, Ltk (not Alk) mediates iridophore differentiation from neural crest-derived cells and pigment progenitor cells in a tissue-specific manner in response to aug-α1, aug-α2, and aug-β ligands. Deficiency in Ltk phenocopies ligand deficiency in iridophore patterning. | PMID:29078341 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | High | The augmentor domain (AD) of AUG-α contains four conserved cysteines forming two intramolecular disulfide bridges, while a fifth primate-specific cysteine in the N-terminal variable region mediates AUG-α dimerization. Both full-length AUG-α and the AD deletion mutant (lacking dimerization) stimulate similar LTK and ALK tyrosine phosphorylation and downstream responses, demonstrating that the augmentor domain is the minimal biologically active unit. | PMID:30061385 | Proceedings of the National Academy of Sciences of the United States of America |
| 2019 | High | LTK is an ER-resident receptor tyrosine kinase. Depletion or pharmacologic inhibition of LTK reduces the number of ER exit sites and slows ER-to-Golgi transport. LTK physically interacts with and phosphorylates Sec12; a phosphoablating mutant of Sec12 reduces ER export efficiency, defining an LTK-Sec12 ER-resident signaling module that regulates proteostasis. | PMID:31227593 | The Journal of cell biology |
| 2021 | High | The CLIP1-LTK fusion protein has constitutively activated kinase activity and transformation potential; Ba/F3 cells expressing CLIP1-LTK undergo apoptosis and proliferation suppression upon treatment with the ALK inhibitor lorlatinib. | PMID:34819663 | Nature |
| 2023 | High | Loss of Ltk and/or Alk in primary mouse embryonic neurons causes a multiple-axon phenotype and delays neuronal migration and cortical patterning in vivo. Mechanistically, loss of Alk and Ltk increases cell-surface expression and activity of Igf-1r, which activates PI3K signaling to drive the excess axon phenotype, placing LTK upstream of Igf-1r/PI3K in neuronal polarity. | PMID:37291945 | EMBO reports |
| 2023 | Medium | Leukocyte tyrosine kinase (Ltk) is the Mendelian determinant of the melanoid axolotl color variant, which lacks iridophores; Ltk CRISPR crispants phenocopy the melanoid loss of iridophores, consistent with Ltk's established role in iridophore differentiation. | PMID:37107662 | Genes |
| 2024 | Medium | Eight LTK mutations corresponding to known ALK resistance mutations confer resistance to lorlatinib in CLIP1-LTK-driven NSCLC; the L650F mutation shows the highest resistance. Gilteritinib overcomes L650F-mediated resistance in vitro and in vivo. In silico modeling suggests L650F attenuates lorlatinib-LTK binding. | PMID:38575808 | Communications biology |
| 2025 | Medium | LTK acts as a regulatory node in the proteostasis network in multiple myeloma cells; LTK inhibition using ALK inhibitors causes immunoglobulin retention in the ER, induces ER stress, and triggers apoptosis of primary MM cells, demonstrating LTK's role in maintaining high secretory output. | PMID:40634511 | Leukemia |
| 2024 | Medium | Cryo-EM reanalysis of ALK-ALKAL2 data reveals both 2:2 and 2:1 receptor:ligand stoichiometries; structural comparison with crystal structures of ALK-ALKAL2 and LTK-ALKAL1 at 2:1 stoichiometry demonstrates a common receptor dimerization mode for ALK and LTK. | PMID:bio_10.1101_2024.08.08.607122 | bioRxiv |
| 2025 | Medium | LTK deficiency in salivary gland epithelial cells reduces CXCL13 expression, which in turn promotes macrophage M2 polarization; in NOD/ShiLtJ mice, LTK knockdown ameliorates submandibular gland tissue damage and reduces autoimmune antigen (Ro52/SSA, La/SSB) secretion, placing LTK upstream of a CXCL13-macrophage polarization axis in Sjögren's syndrome pathogenesis. | PMID:40154092 | Cytokine |

## Citations

- PMID:10445845
- PMID:14695357
- PMID:1655406
- PMID:18849880
- PMID:22347506
- PMID:2357970
- PMID:25331893
- PMID:26630010
- PMID:29078341
- PMID:30061385
- PMID:31227593
- PMID:34819663
- PMID:37107662
- PMID:37291945
- PMID:38575808
- PMID:40154092
- PMID:40634511
- PMID:8084603
- PMID:8380920
- PMID:8427607
- PMID:8995435
- PMID:bio_10.1101_2024.08.08.607122
