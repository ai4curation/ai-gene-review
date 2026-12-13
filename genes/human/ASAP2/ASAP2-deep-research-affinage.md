---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASAP2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O43150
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

# Affinage mechanistic annotation for ASAP2 (human)

## Current model (mechanistic narrative)

ASAP2 is an ARF-GAP protein that couples ARF6 inactivation to actin cytoskeleton remodeling at sites of dynamic membrane reorganization, including focal adhesions and phagocytic cups [PMID:10749932, PMID:11304556]. It binds paxillin directly and, through its GAP activity toward ARF6 (but not ARF1 or ARF5), controls paxillin recruitment to focal adhesions and cell migration; the GAP-inactive mutant fails to recapitulate these effects, establishing catalysis as essential [PMID:10749932, PMID:11304556]. In macrophages ASAP2 governs ARF6- and F-actin-dependent FcγR-mediated phagocytosis [PMID:11304556] and promotes RAC1 activity during efferocytosis [PMID:36432619]. Its activity is gated by post-translational modification: selenoprotein K (Selk)-dependent palmitoylation at cysteine-86 licenses calpain-2 cleavage within the BAR domain, releasing ASAP2 from the maturing phagocytic cup [PMID:27601625], while TAOK3 phosphorylates ASAP2 at four serine residues (S701, S712, S722, S728) to drive its activity in clear cell renal cell carcinoma [PMID:41850541]. In a receptor-stabilizing role, ASAP2 binds CIN85 to disrupt CIN85-c-MET association, blocking c-MET internalization and lysosomal degradation and thereby sustaining HGF/c-MET signaling [PMID:37061723]. Additional reported functions include promotion of EGFR pathway activation in pancreatic ductal adenocarcinoma [PMID:33605496] and negative regulation of claudin-5 junctional localization in CNS endothelial barriers [PMID:41361961].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060089 molecular transducer activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005829 cytosol, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System, R-HSA-5653656 Vesicle-mediated transport
- **partners:** PXN, ARF6, SELENOK, ARL15, SAMHD1, SH3KBP1, TAOK3
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | ASAP2 (PAG3/KIAA0400) binds directly to paxillin (all isoforms) and exhibits ARF-GAP activity toward ARF6 in vitro. Overexpression of ASAP2, but not its GAP-inactive mutant, inhibits paxillin recruitment to focal adhesions and impairs cell migration, without affecting cell adhesion. | PMID:10749932 | Molecular biology of the cell |
| 2001 | High | ASAP2 (PAG3) acts as a GAP for ARF6 (not ARF1 or ARF5) during FcγR-mediated phagocytosis in macrophages. ASAP2 co-localizes with ARF6 and F-actin at phagocytic cups; overexpression of ASAP2 (but not GAP-inactive mutant) blocks F-actin accumulation at phagocytic cups and inhibits phagocytosis. Co-overexpression of ARF6 (but not ARF1/ARF5) rescues phagocytosis in ASAP2-overexpressing cells, confirming ARF6 as the functional substrate. | PMID:11304556 | The Journal of experimental medicine |
| 2016 | High | ASAP2 interacts with selenoprotein K (Selk), which promotes palmitoylation of ASAP2 at cysteine-86. Selk-dependent palmitoylation of ASAP2 is required for its cleavage by calpain-2 within the BAR domain. This cleavage releases ASAP2 from the maturing phagocytic cup and is required for efficient FcγR-mediated phagocytosis. | PMID:27601625 | Journal of leukocyte biology |
| 2017 | Medium | ASAP2 interacts with ARL15 (ADP-ribosylation factor-like GTPase 15) as identified by co-immunoprecipitation. ARL15 acts upstream of ASAP2 in the insulin signaling pathway to regulate PDPK1 activity and AKT phosphorylation. | PMID:28322786 | Biochemical and biophysical research communications |
| 2022 | Medium | ASAP2 promotes RAC1 activity and macrophage efferocytosis in vitro. ASAP2 transcription is upregulated by 1,25(OH)2D3 through a VDR-bound super-enhancer region in its first intron containing three regulatory sub-regions (core, 1,25(OH)2D3-responsive, and inhibitory). ASAP2 also interacts with SAMHD1 and upregulates antiviral-associated gene expression. | PMID:36432619 | Nutrients |
| 2021 | Medium | ASAP2 knockout (CRISPR-Cas9) in pancreatic ductal adenocarcinoma cells impairs cell cycle progression and reduces EGFR phosphorylation, placing ASAP2 upstream of EGFR signaling pathway activation in tumor growth. | PMID:33605496 | Cancer science |
| 2023 | High | ASAP2 directly binds CIN85 (co-immunoprecipitation), thereby disrupting the CIN85-c-MET interaction and antagonizing CIN85-induced c-MET internalization and lysosomal degradation. This sustains HGF/c-MET signaling (evidenced by maintained c-MET, p-AKT, and p-ERK1/2 levels) and promotes HCC malignant phenotypes. CIN85 knockdown rescues the inhibitory effects of ASAP2 knockdown. | PMID:37061723 | Experimental hematology & oncology |
| 2025 | Medium | ASAP2 controls junctional localization of claudin-5 (CLDN-5) in neural endothelial cells. CRISPR/Cas9-mediated suppression of ASAP2 in a genome-wide phenotypic screen leads to significant upregulation of CLDN-5 protein on the cell surface and enhanced barrier tightness, identifying ASAP2 as a negative regulator of claudin-5-based endothelial barrier function. | PMID:41361961 | The FEBS journal |
| 2026 | Medium | TAOK3 kinase interacts with ASAP2 in the cytoplasm and phosphorylates ASAP2 at four serine residues (S701, S712, S722, S728). These phosphorylation events are required for the pro-metastatic activity of the TAOK3-ASAP2 signaling axis in clear cell renal cell carcinoma. | PMID:41850541 | Biochimica et biophysica acta. Molecular basis of disease |

## Citations

- PMID:10749932
- PMID:11304556
- PMID:27601625
- PMID:28322786
- PMID:33605496
- PMID:36432619
- PMID:37061723
- PMID:41361961
- PMID:41850541
