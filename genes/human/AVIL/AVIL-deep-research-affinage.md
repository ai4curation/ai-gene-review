---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AVIL
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75366
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AVIL (human)

## Current model (mechanistic narrative)

AVIL (advillin) is an actin-regulatory protein of the gelsolin/villin family that binds F-actin directly and modulates cytoskeletal dynamics, with a developmental expression restricted to neural crest-derived sensory ganglia [PMID:9664034]. Beyond its developmental role as a marker of neural crest-derived peripheral sensory neurons [PMID:34847180], AVIL functions as a bona fide oncogene: it is necessary and sufficient for tumorigenesis in glioblastoma, where silencing eradicates tumor cells and overexpression transforms immortalized astrocytes, and it acts upstream of the FOXM1→LIN28B oncogenic axis through its regulation of the actin cytoskeleton [PMID:32651364]. F-actin binding is essential to this activity, as AVIL mutants defective in F-actin binding lose tumorigenic capacity [PMID:32651364], and a small-molecule inhibitor that directly binds AVIL and competitively blocks its actin interaction reproduces the AVIL-knockdown transcriptome and downregulates FOXM1 and LIN28B [PMID:41604465]. AVIL similarly drives rhabdomyosarcoma, where it lies upstream of both the PAX3-FOXO1 and RAS pathways and can be activated through a MARS-AVIL gene fusion [PMID:37146302]. AVIL also physically interacts with the ARP2/3 complex to promote DNA damage repair and cisplatin resistance via actin polymerization [PMID:41496412].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-1643685 Disease, R-HSA-73894 DNA Repair
- **partners:** ACTB, ARPC2, MARS1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | Advillin (p92/AVIL) was identified as a new member of the gelsolin/villin family of actin regulatory proteins. The predicted protein has a six-domain structure shared with gelsolin family members and a carboxy-terminal headpiece similar to but distinct from villin. During murine embryonic development, strong expression was observed in dorsal root ganglia and trigeminal ganglia, suggesting a role in neuronal morphogenesis. | PMID:9664034 | Journal of cell science |
| 2002 | Medium | The human AVIL gene encodes advillin, a gelsolin/villin family actin regulatory protein. Its coding region spans 19 exons at chromosome 12q14 and has two transcription start sites at -548 and -664 bp upstream of the ATG. The gene was excluded as a candidate susceptibility gene for IBD2. | PMID:12034507 | Gene |
| 2020 | High | AVIL (advillin) drives tumorigenesis in glioblastoma by regulating the actin cytoskeleton through modulation of F-actin; AVIL mutants that disrupt F-actin binding are defective in tumorigenic capabilities. AVIL acts upstream of FOXM1, which in turn regulates LIN28B. Silencing AVIL nearly eradicated GBM cells in culture and inhibited in vivo xenograft growth, while overexpression promoted proliferation, migration, escape from contact inhibition, and transformation of immortalized astrocytes. | PMID:32651364 | Nature communications |
| 2021 | Low | AVIL regulates the actin cytoskeleton and drives GBM tumorigenesis through the FOXM1-LIN28B oncogenic pathway. Targeting AVIL in GBM is proposed based on the established mechanism of AVIL→FOXM1→LIN28B signaling axis demonstrated in loss-of-function studies. | PMID:34948433 | International journal of molecular sciences |
| 2021 | Medium | AVIL is expressed in neural crest-derived cells (including sensory ganglia). Cre-LoxP-based knockout of oxytocin receptor (OXTR) specifically in Avil-expressing cells demonstrated that AVIL marks neural crest-derived peripheral sensory neurons; this expression pattern was used functionally to probe OXTR-dependent social behaviors. | PMID:34847180 | PloS one |
| 2022 | High | A MARS-AVIL gene fusion (formed by chromosomal inversion) produces an in-frame fusion protein that is critical for rhabdomyosarcoma (RMS) cell tumorigenesis. Additionally, AVIL alone acts as an oncogene in RMS: silencing AVIL nearly eradicated RMS cells and inhibited xenograft growth, while overexpression of AVIL in mesenchymal stem cells induced neoplastic transformation in vitro and in vivo. Mechanistically, AVIL functions upstream of both the PAX3-FOXO1 and RAS oncogenic pathways, connecting the two major subtypes of RMS. | PMID:37146302 | Proceedings of the National Academy of Sciences of the United States of America |
| 2026 | High | A first-in-class small-molecule inhibitor was identified that directly binds AVIL protein and blocks its interaction with actin (its substrate). Treatment with this compound induced a transcriptome profile similar to AVIL siRNA silencing and caused downregulation of FOXM1 and LIN28B, confirming on-target activity and validating the AVIL→FOXM1→LIN28B pathway. The compound exhibited efficacy in five GBM mouse models including orthotopic xenografts, crossed the blood-brain barrier, and could be delivered orally. | PMID:41604465 | Science translational medicine |
| 2026 | Medium | AVIL interacts with the ARP2/3 complex (a key regulator of actin polymerization and DNA damage repair). This interaction promotes cisplatin resistance in osteosarcoma by facilitating DNA damage repair through actin polymerization and cytoskeletal dynamics. AVIL overexpression reduced DNA damage response and increased cell survival; AVIL deficiency reversed these effects. Inhibiting ARP2/3 with CK666 enhanced cisplatin efficacy, confirming the AVIL-ARP2/3 functional axis. | PMID:41496412 | Translational oncology |
| 2026 | Medium | AVIL drives GBM tumor progression through actin cytoskeleton remodeling and activation of the FOXM1-LIN28B oncogenic pathway. A selective small-molecule AVIL inhibitor identified by small molecule microarray mimics AVIL knockdown transcriptomically. AVIL is necessary and sufficient for glioma genesis: silencing eradicates GBM cells and suppresses xenografts; overexpression enhances proliferation, migration, and transformation. | PMID:41805027 | DNA and cell biology |

## Citations

- PMID:12034507
- PMID:32651364
- PMID:34847180
- PMID:34948433
- PMID:37146302
- PMID:41496412
- PMID:41604465
- PMID:41805027
- PMID:9664034
