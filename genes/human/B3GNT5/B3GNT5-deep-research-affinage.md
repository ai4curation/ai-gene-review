---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GNT5
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9BYG0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 10
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B3GNT5 (human)

## Current model (mechanistic narrative)

B3GNT5 encodes a beta-1,3-N-acetylglucosaminyltransferase (Lc3-synthase) that catalyzes transfer of GlcNAc onto lactosylceramide to form the Lc3 core structure, the committed precursor for all lacto- and neolacto-series glycosphingolipids [PMID:19014510, PMID:40847295]. Knockout in mouse ES cells abolishes Lc3-synthase activity and depletes lactoseries GSLs [PMID:19014510], and partial depletion in human cells causes accumulation of the upstream substrates glucosylceramide and lactosylceramide, confirming that the enzyme acts at the LacCer branch point of GSL biosynthesis [PMID:40847295]. This biosynthetic output is physiologically essential: germline B3gnt5 loss causes pre-implantation embryonic lethality, while a second knockout model elimination of lacto-neolacto gangliosides produces systemic defects including B-cell dysfunction with loss of germinal centers, obesity, and reproductive failure [PMID:19014510, PMID:21087515]. In cancer cells, B3GNT5-derived lactoseries GSLs support surface expression of the SSEA-1 antigen and cancer stem cell-like self-renewal, and depletion alters EMT marker expression and dampens receptor tyrosine kinase activation [PMID:35526049, PMID:40847295]. B3GNT5 protein is itself heavily N-glycosylated, a modification required for its stability [PMID:35526049], and its expression is set transcriptionally and post-transcriptionally by upstream regulators including miRNA targeting of its 3'-UTR [PMID:32575164, PMID:34859256].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | High | B3GNT5 (B3gnt5) encodes a beta-1,3-N-acetylglucosaminyltransferase (Lc3-synthase) that catalyzes formation of the Lc3 glycosphingolipid core structure, thereby synthesizing lactoseries-derived GSLs; knockout of B3gnt5 in mouse ES cells reduced Lc3-synthase enzymatic activity and decreased lactoseries GSL levels. | PMID:19014510 | BMC developmental biology |
| 2008 | High | B3gnt5 is essential for murine pre-implantation embryo survival; homozygous B3gnt5-null embryos die before implantation, and B3gnt5 mRNA is expressed in pre-implantation embryos as shown by in situ hybridization. | PMID:19014510 | BMC developmental biology |
| 2010 | High | Using two independent B3gnt5 knockout strategies, loss of Lc3-synthase (B3gnt5) in mice eliminates lacto-neolacto series gangliosides and causes multiple phenotypes including postnatal lethality (~11%), growth retardation (~9%), fur loss, obesity, reproductive defects, splenomegaly, enlarged lymph nodes, decreased splenic B-cell numbers, and loss of germinal centers, establishing that lacto-neolacto series gangliosides are required for B-cell functional integrity and multiple physiological processes. | PMID:21087515 | BMC developmental biology |
| 2022 | Medium | B3GNT5 is required for surface expression of the lactoseries antigen SSEA-1 in basal-like breast cancer cells; knockout of B3GNT5 strongly reduced SSEA-1 surface levels and impeded cancer stem cell-like properties. Additionally, B3GNT5 protein itself is heavily N-glycosylated, and this N-glycosylation is critical for B3GNT5 protein stabilization. | PMID:35526049 | Journal of experimental & clinical cancer research : CR |
| 2020 | Low | Knockdown of B3GNT5 in glioma stem cells (GSCs) decreased neurosphere formation, indicating B3GNT5 is required for GSC self-renewal capacity. | PMID:32677340 | CNS neuroscience & therapeutics |
| 2020 | Medium | miR-30a-5p directly targets the 3'-UTR of B3GNT5 (confirmed by dual-luciferase assay) and reduces B3GNT5 expression, thereby inhibiting ERK and AKT signaling and reducing proliferation, invasion, and migration of trophoblast (hydatidiform mole) cells. | PMID:32575164 | Journal of cellular and molecular medicine |
| 2021 | Medium | B3GNT5 is a direct target of miR-136-5p (validated by luciferase reporter assay); the lncRNA MIR4435-2HG acts as a ceRNA to sponge miR-136-5p, thereby relieving repression of B3GNT5 and promoting liver cancer cell proliferation, migration, and invasion. | PMID:34859256 | Molecular medicine reports |
| 2024 | Low | The transcription factor STAT5B binds the B3GNT5 promoter and enhances its transcriptional activity in pancreatic cancer cells, establishing STAT5B as an upstream transcriptional activator of B3GNT5. | PMID:39319269 | iScience |
| 2025 | Medium | Partial CRISPR-Cas9 depletion of B3GNT5 in HeLa cells led to accumulation of its upstream substrates glucosylceramide (GlcCer) and lactosylceramide (LacCer) as measured by mass spectrometry, confirming B3GNT5 acts downstream of LacCer in the GSL biosynthetic pathway. Depletion also increased chemoresistance, altered EMT marker expression, and decreased activation of multiple receptor tyrosine kinases after serum stimulation. | PMID:40847295 | BMC cancer |
| 2025 | Low | CircTNFRSF19 directly interacts with B3GNT5 mRNA (confirmed by RNA immunoprecipitation) and promotes its N6-methyladenosine (m6A) modification; knockout of CircTNFRSF19 by CRISPR/Cas9 decreased m6A modification levels of B3GNT5 and slowed TNBC cell growth. | PMID:40460976 | SLAS technology |

## Citations

- PMID:19014510
- PMID:21087515
- PMID:32575164
- PMID:32677340
- PMID:34859256
- PMID:35526049
- PMID:39319269
- PMID:40460976
- PMID:40847295
