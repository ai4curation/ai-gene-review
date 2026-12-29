---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN1L
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P0C7T5
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATXN1L (human)

## Current model (mechanistic narrative)

ATXN1L (BOAT1) functions as a stabilizing partner of the transcriptional repressor CIC, and through this complex governs developmental, immune, and oncogenic gene-expression programs [PMID:22014525, PMID:33115448]. It binds CIC and prevents its polyubiquitination and TRIM25-mediated proteasomal degradation independently of ERK activity, so loss of ATXN1L destabilizes CIC and derepresses CIC target genes including the ETS factors ETV1/4/5 [PMID:33115448, PMID:28178529]. ETV4 derepression in turn drives downstream programs: MMP gene induction and extracellular matrix remodeling during lung alveolarization [PMID:22014525], and suppression of Notch1/Notch2 transcription that disrupts marginal zone B cell development and humoral immunity [PMID:39632849]. The CIC-ATXN1L complex also binds an 8-nucleotide motif near interferon and ISG promoters to repress them under homeostasis, with MAPK-driven complex degradation during respiratory viral infection relieving this repression to permit robust IFN/ISG induction [PMID:40132591]. ATXN1L competes with its paralog ATXN1 for incorporation into the CIC complex, and CIC isoforms partition between them, the CIC-S isoform preferentially binding ATXN1L; elevated ATXN1L displaces polyglutamine-expanded ATXN1 and suppresses SCA1 neuropathology [PMID:17322884, PMID:41279815]. Through the CIC-ETS axis, ATXN1L also modulates cancer-cell sensitivity to MAPK pathway inhibitors [PMID:28178529] and maintains hematopoietic stem cell quiescence [PMID:23555280].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0140313 molecular sequestering activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction, R-HSA-392499 Metabolism of proteins
- **partners:** CIC, ATXN1, TRIM25, CBF1, HDAC3
- **complexes:** CIC-ATXN1L complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | ATXN1L (BOAT1) competes with polyglutamine-expanded ATXN1 for incorporation into the native ATXN1-Capicua (CIC) complex; elevated ATXN1L levels suppress SCA1 neuropathology by displacing mutant ATXN1 from this complex. | PMID:17322884 | Nature genetics |
| 2011 | High | ATXN1L forms a complex with the transcriptional repressor CIC; loss of ATXN1L destabilizes CIC protein, leading to derepression of ETV4 and subsequent upregulation of MMP genes (including MMP9), mediating extracellular matrix remodeling during lung alveolarization. | PMID:22014525 | Developmental cell |
| 2011 | Medium | ATXN1L (BOAT1) and ATXN1 are components of the Notch signalling pathway; both proteins bind to the Hey1 promoter and inhibit Notch transcriptional output through direct interactions with CBF1 (a key Notch pathway transcription factor). In Drosophila, BOAT1 compromises Notch activity. | PMID:21475249 | EMBO reports |
| 2017 | High | ATXN1L deletion reduces CIC protein levels and modulates sensitivity to MEK inhibitor trametinib; the ATXN1L-CIC-ETS transcription factor axis mediates resistance to MAPK pathway inhibition, with ectopic ETV1, ETV4, or ETV5 expression phenocopying ATXN1L loss. | PMID:28178529 | Cell reports |
| 2018 | Medium | ATXN1L and CIC have a reciprocal functional relationship: ATXN1LKO and CICKO human cell lines show convergent transcriptomic changes related to mitotic cell cycle and division, indicating the CIC-ATXN1-ATXN1L axis regulates cell cycle progression. | PMID:30093628 | Oncogene |
| 2020 | High | ATXN1L promotes post-translational stability of CIC by preventing its polyubiquitination and proteasomal degradation; loss of ATXN1L leads to accumulation of polyubiquitinated CIC and its degradation via the proteasome, mediated by the E3 ubiquitin ligase TRIM25, independently of ERK activity. | PMID:33115448 | BMC biology |
| 2013 | Medium | ATXN1L (Atxn1L) is a regulator of hematopoietic stem cell (HSC) quiescence; mice lacking Atxn1L have greater numbers of HSCs with elevated proliferation, indicating Atxn1L maintains HSC quiescence. | PMID:23555280 | PLoS genetics |
| 2022 | Medium | ATXN1L binds to CIC and suppresses PYDC1 expression; miR-136-5p targets ATXN1L mRNA, and overexpression of miR-136-5p suppresses pyroptosis by inhibiting ATXN1L-CIC binding and thereby promoting PYDC1 expression in cardiomyocytes. | PMID:35084609 | Apoptosis |
| 2022 | Medium | ATXN1L promotes deacetylation of histone H3 through HDAC3, thereby inhibiting NOL3 promoter activity and expression; ChIP confirmed ATXN1L and HDAC3 binding to the NOL3 promoter, promoting cardiomyocyte apoptosis and pyroptosis. | PMID:35414011 | Journal of molecular medicine |
| 2024 | High | ATXN1L, as part of the CIC-ATXN1L complex, is required for marginal zone B (MZB) cell development; ATXN1L deficiency specifically disrupts Notch signaling in MZB cells through ETV4 de-repression, which inhibits Notch1 and Notch2 transcription; this pathway also controls humoral immune responses and LPS-induced sepsis progression. | PMID:39632849 | Nature communications |
| 2025 | High | The CIC-ATXN1L complex binds to an 8-nucleotide motif near IFN and ISG promoters and represses their expression under homeostatic conditions; during respiratory viral infection, MAPK pathway activation leads to rapid degradation of the CIC-ATXN1L complex, relieving repression and enabling robust IFN and ISG induction. | PMID:40132591 | Cell host & microbe |
| 2025 | Medium | CIC-S isoform preferentially interacts with ATXN1L, while CIC-L isoform preferentially interacts with ATXN1; loss of CIC-S causes perinatal lethality phenocopying ATXN1L knockout, whereas loss of CIC-L causes cognitive deficits phenocopying ATXN1 knockout, demonstrating isoform-specific paralog interactions. | PMID:41279815 | bioRxiv |

## Citations

- PMID:17322884
- PMID:21475249
- PMID:22014525
- PMID:23555280
- PMID:28178529
- PMID:30093628
- PMID:33115448
- PMID:35084609
- PMID:35414011
- PMID:39632849
- PMID:40132591
- PMID:41279815
