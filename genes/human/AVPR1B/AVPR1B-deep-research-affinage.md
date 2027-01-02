---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AVPR1B
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P47901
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

# Affinage mechanistic annotation for AVPR1B (human)

## Current model (mechanistic narrative)

AVPR1B (V1bR) is a vasopressin-responsive G protein-coupled receptor that couples AVP signaling to neuroendocrine, behavioral, and metabolic outputs [PMID:20846299, PMID:39217353]. On anterior pituitary corticotrophs it mediates AVP-stimulated ACTH release during acute stress, since genetic knockout and selective pharmacological antagonism both blunt stress-induced ACTH and corticosterone responses [PMID:20846299], an effect confirmed across additional stress paradigms and species by antagonist blockade [PMID:23580725]. In Cushing's disease corticotropinomas, AVPR1B is dramatically overexpressed and drives desmopressin-induced ACTH hypersecretion and proliferative/Ca2+ responses that are abolished by an AVPR1B-selective antagonist, with receptor levels correlating with plasma ACTH [PMID:23884782]; this overexpression is driven by USP8 mutations that upregulate AVPR1B promoter activity [PMID:35451730]. Beyond the HPA axis, AVPR1B is expressed exclusively in pancreatic α cells, where AVP-stimulated glucagon secretion promotes glucose-dependent insulin release from β cells via paracrine GLP-1R signaling [PMID:39217353], and in the dorsal hippocampus it modulates anxiety-related behavior in a subregion-specific manner [PMID:18508119].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | AVPR1B is the receptor responsible for desmopressin (DDAVP)-induced ACTH secretion selectively in corticotropinoma cells but not in normal pituitary or other adenoma cells. Desmopressin triggered Ca2+ kinetics, ACTH expression/release, and proliferative responses in corticotropinoma primary cultures; an AVPR1B-selective antagonist completely blocked these effects. AVPR1B expression levels in corticotropinomas were dramatically elevated and positively correlated with plasma ACTH levels. | PMID:23884782 | The Journal of clinical endocrinology and metabolism |
| 2010 | High | Avpr1b on anterior pituitary corticotrophs mediates AVP-stimulated ACTH release in response to acute stress. Both genetic knockout of Avpr1b and pharmacological blockade with a novel Avpr1b antagonist significantly reduced plasma ACTH increases following acute restraint and forced swimming stress. Plasma corticosterone was also reduced in male (but not female) knockout or antagonist-treated mice under restraint stress. | PMID:20846299 | Journal of neuroendocrinology |
| 2013 | Medium | V1bR (AVPR1B) blockade with the selective antagonist Nelivaptan negatively affected the increase in blood ACTH caused by acute heat stress in rats, directly confirming the positive role of AVP in regulating ACTH secretion from the pituitary via V1bR. Circulating AVP was found to influence intrapituitary V1bR levels under heat stress conditions. | PMID:23580725 | The Journal of experimental biology |
| 2008 | Medium | Avpr1b in the dorsal hippocampus, but not the ventral hippocampus, mediates anxiety-related behavior in rats. Microinfusion of a selective Avpr1b antagonist (SSR 149415) into the dorsal hippocampus reduced anxiety-like behavior in the elevated plus-maze, whereas the same treatment in the ventral hippocampus had no effect. Neither antagonist reduced anxiety in the shock-probe burying test, indicating response specificity. | PMID:18508119 | Neuropeptides |
| 2022 | Medium | USP8 mutations in corticotropinoma cells upregulate AVPR1B promoter activity, thereby increasing AVPR1B expression and enhancing ACTH responsiveness to desmopressin (DDAVP) stimulation in Cushing's disease. DDAVP responsiveness correlated with AVPR1B (but not AVPR2) expression levels, and overexpression of mutant USP8 enhanced Avpr1b promoter activity compared to wild-type USP8. | PMID:35451730 | Pituitary |
| 2024 | Medium | V1bR (AVPR1B) is expressed exclusively in pancreatic α cells (not β cells). AVP activates V1bR on α cells to stimulate glucagon secretion, and the secreted glucagon then promotes glucose-dependent insulin secretion from β cells in a paracrine manner by activating GLP-1R (but not GCGR) on β cells. AVP-induced insulin secretion from whole islets (but not isolated β cells) was blocked by a V1bR-selective antagonist. | PMID:39217353 | Cell & bioscience |

## Citations

- PMID:18508119
- PMID:20846299
- PMID:23580725
- PMID:23884782
- PMID:35451730
- PMID:39217353
