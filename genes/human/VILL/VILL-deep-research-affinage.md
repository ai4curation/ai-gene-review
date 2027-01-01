---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/VILL
affinage_run_date: 2026-06-11T09:02:06
uniprot_accession: O15195
self_evaluation_pairwise: 
faith_pct: 100.0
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

# Affinage mechanistic annotation for VILL (human)

## Current model (mechanistic narrative)

VILL (villin-like protein) is an actin-regulatory protein required for the formation of apical microvilli in absorptive epithelial cells [PMID:24410933]. In teleost gill ionocytes, VILL localizes to the apical cortex alongside microvilli under hypoosmotic conditions, and its loss by morpholino knockdown eliminates the apical protrusions of ionocytes and pavement cells, establishing it as essential for microvillus assembly during hypoosmotic adaptation [PMID:24410933]. Beyond its cytoskeletal role, VILL binds directly to the E3 ubiquitin ligase LMO7 in the cytoplasm of nasopharyngeal carcinoma cells and suppresses cell proliferation; overexpression of LMO7 partially reverses this anti-proliferative effect, placing VILL upstream of LMO7 in proliferation control [PMID:40415426]. The biochemical mechanism by which VILL organizes actin and the molecular link between its microvillar and LMO7-suppressing activities have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005856 cytoskeleton, GO:0005829 cytosol
- **pathway (Reactome):** *(none)*
- **partners:** LMO7
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | Medaka villin 1-like protein (VILL) localizes to the apical region of gill ionocytes along with microvilli in freshwater-acclimated fish, and morpholino knockdown of VILL eliminates apical protrusions (microvilli) of ionocytes and pavement cells in trunk epithelia of embryos, establishing VILL as required for microvillus formation in absorptive ionocytes during hypoosmotic adaptation. | PMID:24410933 | Frontiers in zoology |
| 2016 | Low | In milkfish (Chanos chanos) gills, VILL protein is expressed in a hypoosmotic-dependent manner specifically in lamellar ionocytes (not filament ionocytes), and its expression correlates with the presence of microvilli on the apical surfaces of these cells in freshwater-acclimated fish, consistent with a role in microvillus formation in lamellar ionocytes during hyperosmoregulation. | PMID:27557990 | Comparative biochemistry and physiology. Part A, Molecular & integrative physiology |
| 2025 | Medium | VILL interacts directly with the E3 ubiquitin ligase LMO7 in nasopharyngeal carcinoma (NPC) cell lines (HONE1 EBV and S18), the two proteins co-localize in the cytoplasm, and overexpression of LMO7 partially counteracts the anti-proliferative effect of VILL, placing VILL upstream of LMO7 oncogenic function in NPC proliferation control. | PMID:40415426 | Nan fang yi ke da xue xue bao = Journal of Southern Medical University |

## Citations

- PMID:24410933
- PMID:27557990
- PMID:40415426
