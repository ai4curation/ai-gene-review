---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARSF
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54793
self_evaluation_pairwise: win
faith_pct: 66.66666666666667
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

# Affinage mechanistic annotation for ARSF (human)

## Current model (mechanistic narrative)

ARSF encodes a catalytically active arylsulfatase, established by heterologous expression in COS cells where it produced a heat-labile sulfatase activity that, unlike the related ARSE, is not inhibited by warfarin [PMID:9192838]. Its enzymatic competence was independently confirmed in vitro using the 4-methylumbelliferyl sulfate assay, which detected activity for ARSF (and ARSC, ARSE) but not ARSD [PMID:11177574]. ARSF protein localizes to the acrosome region of sperm, and a reduced proportion of acrosome-positive sperm in subfertile stallions with impaired acrosomal exocytosis links ARSF to acrosomal function [PMID:38816557]. Beyond these findings, the specific physiological substrate of ARSF and the mechanistic basis of its acrosomal role have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity
- **localization:** *(none)*
- **pathway (Reactome):** *(none)*
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | Medium | Expression of ARSF cDNA in COS cells resulted in a heat-labile arylsulfatase activity that is not inhibited by warfarin, establishing that ARSF encodes a functionally active arylsulfatase and distinguishing it from ARSE (which is warfarin-inhibited). | PMID:9192838 | Genomics |
| 2000 | Medium | ARSF (along with ARSC and ARSE) demonstrated sulfatase activity in the 4-methylumbelliferyl sulfate (4-MUS) in vitro assay, in contrast to ARSD which showed no activity, confirming that ARSF is a catalytically active sulfatase. | PMID:11177574 | DNA and cell biology |
| 2024 | Low | ARSF protein was detected by immunofluorescence at the acrosome region of sperm from fertile stallions; subfertile stallions with impaired acrosomal exocytosis showed a lower proportion of sperm with ARSF signal at the acrosome, suggesting a functional role of ARSF at the acrosome. | PMID:38816557 | Scientific reports |

## Citations

- PMID:11177574
- PMID:38816557
- PMID:9192838
