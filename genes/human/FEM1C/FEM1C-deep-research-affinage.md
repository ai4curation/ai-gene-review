---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FEM1C
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q96JP0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FEM1C (human)

## Current model (mechanistic narrative)

FEM1C is a substrate-recognition receptor of the CRL2 (Cullin2-RING) E3 ubiquitin ligase that targets proteins bearing C-terminal arginine degrons (Arg/C-degrons) for proteasomal degradation [PMID:33398170]. Crystal structures of FEM1C bound to its degron, together with biochemical and mutagenesis studies, established that the receptor uses a semi-open binding pocket in which the extreme C-terminal arginine is the principal recognition determinant, and that the pocket extends to accept R/K-X-R and R/K-X-X-R C-terminal motifs [PMID:33398170, PMID:37339537]. The conserved Asp126 residue is required for substrate engagement, as a de novo missense variant at this position impairs substrate binding in vitro and produces synaptic dysfunction in a C. elegans model, linking FEM1C activity to neuronal function [PMID:36336956]. Loss of FEM1C by knockdown in colorectal cancer cells drives migration, invasion, proliferation, and an epithelial-to-mesenchymal transition phenotype with enhanced metastasis in vivo, identifying it as a suppressor of EMT-related pathways [PMID:34733943]. The specific physiological substrates degraded through FEM1C in these neuronal and cancer contexts have not been identified in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140097 catalytic activity, acting on DNA
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins
- **partners:** CUL2
- **complexes:** CRL2 (Cullin2-RING ubiquitin ligase)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | High | FEM1C is a substrate receptor of the CRL2 (Cullin2-RING) ubiquitin ligase complex that recognizes the C-terminal arginine degron (Arg/C-degron) via a semi-open binding pocket, with the extreme C-terminal arginine being the major structural determinant for recognition. Crystal structures of FEM1C in complex with the Arg/C-degron, combined with biochemical and mutagenesis studies, established this molecular mechanism. | PMID:33398170 | Nature chemical biology |
| 2023 | Medium | FEM1C recognizes proteins bearing an R/K-X-R or R/K-X-X-R motif at the C-terminus for ubiquitin-proteasome-mediated degradation. A fluorescent probe (ES148, Ki = 1.6 µM) was developed and validated by fluorescence polarization and isothermal titration calorimetry as a competitive ligand for the FEM1C substrate-binding site, confirming the binding pocket is druggable. | PMID:37339537 | Bioorganic & medicinal chemistry |
| 2023 | Medium | A de novo missense variant at the conserved Asp126 residue of FEM1C (equivalent to Asp133 in C. elegans FEM-1) impairs substrate binding in vitro and causes synaptic dysfunction (not muscle dysfunction) in a C. elegans model, as evidenced by aldicarb sensitivity but not levamisole sensitivity, placing FEM1C function at the synapse in neuronal contexts. | PMID:36336956 | Human molecular genetics |
| 2021 | Medium | Knockdown of FEM1C in colorectal cancer cells promotes cell migration, invasion, and proliferation in vitro, and enhances liver and lung metastasis in vivo, accompanied by an epithelial-to-mesenchymal transition (EMT) phenotype, indicating FEM1C acts as a suppressor of EMT-related pathways. | PMID:34733943 | Annals of translational medicine |
| 2003 | Low | Vertebrate FEM1C proteins (human, mouse, zebrafish) are conserved members of the FEM1 family and uniquely terminate with a C-terminal arginine residue, distinguishing them from other FEM-1 family members; human FEM1C maps to chromosome 5q22. | PMID:14527725 | Gene |
| 2009 | Low | FEM1C-Z protein localizes to the cytoplasm in zebra finch fibroblast cells, consistent with cytoplasmic localization observed in C. elegans. | PMID:19139913 | Chromosoma |

## Citations

- PMID:14527725
- PMID:19139913
- PMID:33398170
- PMID:34733943
- PMID:36336956
- PMID:37339537
