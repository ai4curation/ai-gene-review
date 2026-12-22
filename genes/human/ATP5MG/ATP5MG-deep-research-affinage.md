---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5MG
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75964
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 4
citation_count: 4
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5MG (human)

## Current model (mechanistic narrative)

ATP5MG (ATP5L) encodes a subunit of the mitochondrial F0 ATP synthase whose abundance is regulated to match cellular ATP output, with the available evidence centered on its post-transcriptional and post-translational control rather than direct biochemical characterization of its role within the complex. In stored human platelets, miR-570-3p directly targets two sites in the ATP5L 3' UTR, and miR-570-3p overexpression lowers ATP5L mRNA with concomitant loss of cellular ATP, linking ATP5L expression level to ATP-generating capacity [PMID:27561077]. ATP5MG protein is also subject to lactylation in mouse muscle: moderate-intensity exercise reduces its lactylation while increasing its protein abundance, with enrichment in oxidative phosphorylation and thermogenesis pathways [PMID:39935788]. In a high-fat-diet cardiac dysfunction model, ATP5MG was placed downstream of a PKCα–ERK–EGR1–AGO2–HMGCS2 ketogenesis axis in cardiomyocytes by proteomics and functional knockdown [PMID:41784225]. Beyond these regulatory observations, the catalytic contribution and precise structural role of ATP5MG within the F0 complex have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** mitochondrial F0 ATP synthase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | Medium | miR-570-3p directly targets two sites in the 3' UTR of ATP5L (ATP5MG) mRNA in platelets; overexpression of miR-570-3p reduced ATP5L mRNA levels and caused concomitant ATP loss, establishing a miRNA-mediated regulatory mechanism for this subunit during platelet storage. | PMID:27561077 | Platelets |
| 2026 | Medium | ATP5MG was identified as a key downstream target of the AGO2/HMGCS2-mediated β-hydroxybutyrate over-production pathway in cardiomyocytes; proteomics and functional assays placed ATP5MG downstream of the PKCα-ERK-EGR1-AGO2-HMGCS2 axis in high-fat diet-induced cardiac dysfunction. | PMID:41784225 | European heart journal |
| 2025 | Low | In a mouse moderate-intensity exercise model, ATP5MG (Atp5mg) protein was found to undergo lactylation; exercise significantly decreased the lactylation level of Atp5mg while simultaneously increasing its protein expression level, with enrichment in oxidative phosphorylation and thermogenesis pathways, suggesting lactylation negatively regulates Atp5mg abundance or activity. | PMID:39935788 | Frontiers in cell and developmental biology |
| 2025 | Low | ATP5MG (ATP5L) was identified as an interactor of SARS-CoV-2 NSP6 in an in silico protein-protein interaction network analysis; however, this is a computational prediction without direct experimental validation in this paper. | PMID:41126309 | Cardio-oncology (London, England) |

## Citations

- PMID:27561077
- PMID:39935788
- PMID:41126309
- PMID:41784225
