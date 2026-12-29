---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATPSCKMT
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q6P4H8
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 5
citation_count: 4
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATPSCKMT (human)

## Current model (mechanistic narrative)

ATPSCKMT (FAM173B) is a mitochondrial lysine methyltransferase that controls ATP synthase assembly and links mitochondrial metabolism to the chronification of pain [PMID:30530489, PMID:29444090]. It trimethylates Lys-43 of the ATP synthase c-subunit (ATPSc); loss of this modification causes aberrant incorporation of ATPSc into the ATP synthase complex, reducing ATP synthesis and mitochondrial respiration [PMID:30530489]. The enzyme reaches mitochondria through an atypical, noncleavable targeting sequence [PMID:30530489]. In sensory neurons, its methyltransferase activity hyperpolarizes mitochondria and generates ROS that activate macrophages and microglia, driving the transition from acute to chronic inflammatory and neuropathic pain; knockdown reduces persistent pain while neuronal overexpression enhances it [PMID:29444090]. Consistent with this, ATPSCKMT is upregulated in hyperalgesic priming and produces mitochondrial and metabolic disturbances, and its knockdown, inhibition of mitochondrial respiration, or supplementation of the affected metabolite each restores resolution of inflammatory pain [PMID:37944527]. Overexpression alone does not confer cellular transforming capacity [PMID:16328025].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2018 | High | FAM173B (ATPSCKMT) is a mitochondrial lysine methyltransferase that trimethylates Lys-43 of the ATP synthase c-subunit (ATPSc). CRISPR/Cas9 KO of FAM173B abrogated ATPSc Lys-43 trimethylation, and this was restored by complementation with enzymatically active FAM173B or a C. elegans orthologue. Loss of Lys-43 methylation caused aberrant incorporation of ATPSc into the ATP synthase complex, decreased ATP-generating ability, and decreased mitochondrial respiration. | PMID:30530489 | The Journal of biological chemistry |
| 2018 | High | FAM173B (ATPSCKMT) promotes chronic inflammatory and neuropathic pain via its methyltransferase activity in sensory neurons. Knockdown reduced persistent pain, while sensory neuron overexpression enhanced it. FAM173B methyltransferase activity hyperpolarized mitochondria and promoted macrophage/microglia activation through a reactive oxygen species (ROS)-dependent pathway. | PMID:29444090 | PLoS biology |
| 2018 | Medium | FAM173B (ATPSCKMT) contains an atypical, noncleavable mitochondrial targeting sequence responsible for its localization to mitochondria. | PMID:30530489 | The Journal of biological chemistry |
| 2023 | High | In a mouse model of hyperalgesic priming, ATPSCKMT expression is upregulated in sensory neurons and causes mitochondrial and metabolic disturbances. Knockdown of ATPSCKMT expression (or inhibition of mitochondrial respiration, or supplementation of the affected metabolite) was sufficient to restore resolution of inflammatory pain and prevent chronic pain development. | PMID:37944527 | Cell reports. Medicine |
| 2006 | Medium | JS-2 (FAM173B/ATPSCKMT) overexpression in NIH 3T3 cells did NOT cause foci formation in confluence growth, colony formation in soft agar, or tumor formation in nude mice (unlike JS-1). JS-2 overexpression lacked transforming capacity. | PMID:16328025 | International journal of molecular medicine |

## Citations

- PMID:16328025
- PMID:29444090
- PMID:30530489
- PMID:37944527
