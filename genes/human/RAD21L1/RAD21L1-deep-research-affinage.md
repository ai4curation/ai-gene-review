---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RAD21L1
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: Q9H4I0
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for RAD21L1 (human)

## Current model (mechanistic narrative)

RAD21L1 (RAD21L) is a meiosis-specific α-kleisin subunit of cohesin that drives homologous chromosome pairing and germline genome organization during early meiotic prophase I [PMID:21242291, PMID:41032613]. It assembles into a distinct meiotic cohesin complex by associating with SMC3, the meiosis-specific STAG3, and either SMC1α or SMC1β, replacing the mitotic RAD21 kleisin during premeiotic S phase and localizing to axial/lateral elements from leptotene to mid-pachytene before disappearing as RAD21 returns [PMID:21242291, PMID:21527826]. Within the synaptonemal complex it occupies a position interior to REC8, bridges unsynapsed axes, and overlaps with recombination intermediates, consistent with a role in homolog association rather than sister-chromatid cohesion; genetically it is specifically required for pericentromeric heterochromatin clustering while STAG3/REC8 cohesins mediate centromeric cohesion [PMID:27172213, PMID:27665783]. Its N-terminal winged-helix domain is essential for SMC3 binding, and ectopic RAD21L is sufficient to shorten the distance between homologous chromosomes in somatic cells, demonstrating intrinsic homolog-adjacency activity [PMID:28239026]. Loss of RAD21L1 disrupts bouquet formation and 3D chromatin organization, reduces inter/intrachromosomal interactions, and dysregulates transcription preferentially on sex chromosomes [PMID:41032613]; in zebrafish its loss causes juvenile oogenesis failure and Tp53-dependent, Spo11-independent female-to-male sex reversal [PMID:34138874]. Beyond meiosis, RAD21L1 interacts with DNMT1 and modulates DNA methylation in a spermatogonial stem-cell reprogramming context [PMID:41098129].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity, GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity
- **localization:** GO:0000228 nuclear chromosome, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-1640170 Cell Cycle
- **partners:** SMC3, SMC1A, SMC1B, STAG3, REC8, DNMT1
- **complexes:** meiosis-specific cohesin complex (RAD21L-SMC3-SMC1α/SMC1β-STAG3)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | RAD21L (RAD21L1) is a novel kleisin subunit of cohesin complexes that associates with SMC3, STAG3, and either SMC1α or SMC1β, forming meiosis-specific cohesin complexes. It is expressed exclusively in early meiosis in mice, replacing RAD21 in premeiotic S phase, localizing to axial/lateral elements from leptotene to mid-pachytene, then disappearing as RAD21 reappears. Its disappearance at mid-pachytene correlates with completion of DSB repair and crossover formation. | PMID:21242291 | The Journal of cell biology |
| 2011 | High | RAD21L (RAD21L1) interacts with cohesin subunits SMC1α, SMC1β, SMC3, and the meiosis-specific STAG3, establishing the existence of a meiotic-specific cohesin complex distinct from the mitotic RAD21-containing complex and from the REC8-containing meiotic complex. | PMID:21527826 | Cell cycle (Georgetown, Tex.) |
| 2016 | High | Genetic epistasis analysis in double-knockout mice demonstrated that RAD21L cohesins are specifically required for normal clustering of pericentromeric heterochromatin, while STAG3/REC8 cohesins are the primary complex required for centromeric cohesion. Rec8, Rad21L double mutants showed an earlier 'leptotene-like' arrest with complete absence of STAG3 loading compared to single knockouts, indicating cooperative roles in axis formation. | PMID:27172213 | G3 (Bethesda, Md.) |
| 2016 | Medium | Super-resolution 3D-SIM microscopy revealed that RAD21L and REC8 occupy distinct positions within the synaptonemal complex: both localize at the junction between lateral elements and transverse filaments, but RAD21L is positioned interior to REC8 sites. Some RAD21L signals were observed bridging between unsynapsed axial element regions at zygotene, and recombination intermediate signals overlapped more with RAD21L than REC8, supporting a role for RAD21L in homolog association rather than sister chromatid cohesion. | PMID:27665783 | The Journal of reproduction and development |
| 2017 | Medium | Ectopic expression of GFP-RAD21L in somatic cells significantly shortened the distance between homologous chromosomes (assessed by FISH for chromosomes X and 11), promoting homolog adjacency resembling meiotic pairing. This effect was not observed with GFP-RAD21. Deletion of the N-terminal winged helix domain of RAD21L abolished its association with SMC3 and eliminated the homolog adjacency phenotype, indicating the winged helix domain is required for cohesin complex formation and homolog pairing activity. | PMID:28239026 | The Journal of reproduction and development |
| 2021 | Medium | In zebrafish, Rad21l1 localizes to unsynapsed chromosome axes and between axes of the mature tripartite synaptonemal complex in both sexes. Knockout of rad21l1 causes nearly all mutants to develop as fertile males due to juvenile oogenesis defects triggering female-to-male sex reversal via Tp53-mediated apoptosis/arrest. This checkpoint response is not linked to a defect in repairing Spo11-induced DSBs, as spo11 deletion did not suppress sex reversal. | PMID:34138874 | PLoS genetics |
| 2023 | Medium | Quantitative western blot analysis using CRISPR/Cas9 knock-in mice expressing 3×FLAG-tagged RAD21L or REC8 established that there are approximately 413,000 RAD21L molecules and 453,000 REC8 molecules per spermatocyte in early prophase I, providing absolute quantification of meiotic cohesin stoichiometry. | PMID:36740274 | The Journal of reproduction and development |
| 2025 | High | RAD21L1 deficiency impairs meiotic chromatin 3D organization, reducing inter/intrachromosomal interactions in primary spermatocytes and disrupting bouquet formation, resulting in increased telomeric interactions between heterologous chromosomes. RAD21L deletion also causes transcriptional dysregulation in spermatogonia and primary spermatocytes, predominantly affecting sex chromosomes. | PMID:41032613 | Science advances |
| 2025 | Medium | RAD21L1 overexpression in human Sertoli cells reprograms them into spermatogonial stem cells (SSCs) and interacts with DNMT1 in these reprogrammed cells. RAD21L1 overexpression upregulates DNMT1 expression, and whole-genome bisulfite sequencing showed that RAD21L1 modulates DNA methylation during the reprogramming process. RAD21L1 mutation decreases stemness maintenance of human SSCs and DNMT1 expression levels. | PMID:41098129 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) |

## Citations

- PMID:21242291
- PMID:21527826
- PMID:27172213
- PMID:27665783
- PMID:28239026
- PMID:34138874
- PMID:36740274
- PMID:41032613
- PMID:41098129
