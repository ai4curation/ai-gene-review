---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5PB
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P24539
self_evaluation_pairwise: win
faith_pct: 75.0
n_discoveries: 3
citation_count: 3
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5PB (human)

## Current model (mechanistic narrative)

ATP5PB (subunit b) is a component of the F0 sector of the mitochondrial ATP synthase, where it forms part of the peripheral stalk and directly contacts cardiolipin in the inner mitochondrial membrane [PMID:23872101]. In cardiac interfibrillar mitochondria this subunit b–cardiolipin interaction is lost in type 1 diabetes, coinciding with diminished ATP synthase activity, linking the lipid contact to enzyme function [PMID:23872101]. Genetic deletion of the membrane domain of subunit b in human cells preserves the calcium-triggered, cyclosporin A–sensitive permeability transition pore, establishing that this domain is dispensable for permeability transition pore formation [PMID:28784775]. Subunit b is susceptible to covalent modification at cysteine residues by reactive electrophiles such as 6PPD-quinone, and this adduction tracks with reduced respiratory chain Complex I and IV activities, lowered ATP content and membrane potential, and elevated mitochondrial ROS [PMID:41714849]. Beyond these observations, the structural and regulatory mechanisms of ATP5PB have not been further characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008289 lipid binding
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** mitochondrial ATP synthase (F0 complex)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | High | Genetic disruption of ATP5F1 (subunit b membrane domain) in HAP1 cells (HAP1-Δb) demonstrated that the membrane domain of subunit b does not contribute to formation of the mitochondrial permeability transition pore (PTP), as the characteristic PTP properties were preserved in cells lacking this domain. | PMID:28784775 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | Medium | ATP5F1 (subunit b of the ATP synthase F0 complex) directly interacts with cardiolipin in cardiac interfibrillar mitochondria; this interaction is significantly decreased in type 1 diabetic interfibrillar mitochondria, coinciding with reduced ATP synthase activity. | PMID:23872101 | Life sciences |
| 2026 | Medium | 6PPDQ covalently binds to ATP5PB (subunit b of ATP synthase) via its cysteine residues, and this binding is associated with decreased Complex I and IV enzymatic activities, reduced cellular ATP content, reduced mitochondrial membrane potential, and elevated mitochondrial ROS. | PMID:41714849 | Chemical research in toxicology |

## Citations

- PMID:23872101
- PMID:28784775
- PMID:41714849
