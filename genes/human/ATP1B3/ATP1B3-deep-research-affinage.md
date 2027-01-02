---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1B3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54709
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP1B3 (human)

## Current model (mechanistic narrative)

ATP1B3 is the β3 subunit of the Na+/K+-ATPase, associating with the catalytic α subunit at cell membranes to support ion-pump assembly and activity [PMID:17176442]. Its maturation is governed in the endoplasmic reticulum by CASPR1, which binds the non-glycosylated core form of ATP1B3 (but not the α1 subunit) to drive ATP1B3 glycosylation and plasma-membrane trafficking of the assembled pump; loss of CASPR1 blocks ATP1B3 glycosylation and α1/β3 surface localization, lowering Na+/K+-ATPase activity and impairing glutamate efflux across the blood-brain barrier [PMID:30792309]. Beyond ion transport, ATP1B3 acts as an antiviral host factor through several routes: it binds the Enterovirus 71 3A protein and restricts EV71 replication by enhancing type-I interferon production [PMID:27240146], and it restricts hepatitis B virus by activating the NF-κB pathway (P65 phosphorylation and nuclear import) to raise IFN-α, IL-6, and BST-2 levels [PMID:31556466] and, independently of NF-κB, by binding HBV large and medium envelope proteins to drive their polyubiquitination and proteasomal degradation [PMID:33534085]. ATP1B3 also serves as a co-factor that accelerates BST-2 degradation and lowers BST-2 surface expression, thereby tuning BST-2-dependent HIV-1 restriction and NF-κB activation [PMID:26694617].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-168256 Immune System
- **partners:** ATP1A1, CASPR1, BST-2
- **complexes:** Na+/K+-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | Medium | ATP1B3 interacts with the 3A protein of Enterovirus 71 (EV71), as identified by yeast two-hybrid assay. EV71 infection elevates ATP1B3 expression, and ATP1B3 inhibits EV71 replication by enhancing production of type-I interferons. | PMID:27240146 | Virology |
| 2015 | Medium | ATP1B3 binds BST-2 (identified by co-immunoprecipitation) and acts as a co-factor that accelerates BST-2 degradation, reducing BST-2 surface expression. Depletion of ATP1B3 in BST-2-positive HeLa cells increases HIV-1 restriction and NF-κB activation in a BST-2-dependent manner. | PMID:26694617 | The Journal of biological chemistry |
| 2019 | High | CASPR1 binds the non-glycosylated core form of ATP1B3 (not the α1 subunit) in the endoplasmic reticulum of brain microvascular endothelial cells, facilitating ATP1B3 glycosylation and plasma membrane trafficking of the Na+/K+-ATPase complex. CASPR1 knockdown reduces ATP1B3 glycosylation, prevents plasma membrane localization of ATP1B3 and α1 subunit, reduces Na+/K+-ATPase activity, and impairs glutamate efflux across the blood-brain barrier. | PMID:30792309 | The Journal of biological chemistry |
| 2006 | Medium | The ATP1B3 (β3) subunit associates with the α subunit of Na,K-ATPase, as demonstrated by immunoprecipitation from cell membranes. ATP1B3 is expressed on peripheral blood leukocytes and is detectable on thalassemic red blood cell membranes (epitope cryptic in normal RBCs). | PMID:17176442 | Tissue antigens |
| 2019 | Medium | ATP1B3 overexpression activates the NF-κB pathway (inducing P65 expression, phosphorylation, and nuclear import), which in turn increases IFN-α and IL-6 production and upregulates BST-2 expression, collectively restricting hepatitis B virus (HBV) replication and HBsAg/HBeAg secretion. NF-κB inhibitor Bay11 reverses ATP1B3-mediated HBV restriction, confirming NF-κB dependence. | PMID:31556466 | Journal of medical virology |
| 2021 | Medium | ATP1B3 restricts HBV replication by a second, NF-κB-independent mechanism: it interacts directly with HBV large (LHBs) and medium (MHBs) envelope proteins (Co-IP), induces their polyubiquitination, and promotes their degradation via the proteasome pathway (reversed by MG132). ATP1B3 did not affect intracellular HBV DNA/RNA or HBV promoter activities. | PMID:33534085 | Virologica Sinica |
| 2025 | Low | In glioma cells, ATP1B3 knockdown reduces proliferation, migration, and invasion, accompanied by decreased expression of downstream MAPK pathway components (p-Raf1, p-MEK1/2, p-ERK1/2) and NF-κB components (p-IκBα, p-P65), as well as reduced Cyclin D1 and VEGFA. ATP1B3 does not directly bind PPP1CA (immunoprecipitation was negative), but PPP1CA expression is reduced after ATP1B3 knockdown, suggesting indirect regulation. | PMID:40027130 | Frontiers in oncology |

## Citations

- PMID:17176442
- PMID:26694617
- PMID:27240146
- PMID:30792309
- PMID:31556466
- PMID:33534085
- PMID:40027130
