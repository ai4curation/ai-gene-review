---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ST8SIA6
affinage_run_date: 2026-06-10T07:46:42
uniprot_accession: P61647
self_evaluation_pairwise: win
n_discoveries: 8
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ST8SIA6 (human)

## Current model (mechanistic narrative)

ST8SIA6 is an α2,8-sialyltransferase that generates α2,8-linked disialic acids on cell-surface glycoproteins, and these structures act as ligands for inhibitory Siglec receptors to dampen immune responses [PMID:34074677]. It directly sialylates the glycoproteins CD24 [PMID:39791710] and the T-cell glycoproteins CD43 and CD45 [PMID:42134318], and the resulting disialic acids engage Siglec receptors—murine Siglec-E and human Siglec-7 and -9—on innate and adaptive immune cells [PMID:34074677]. Through this axis, ST8SIA6 suppresses antitumor immunity: tumor expression promotes M2 macrophage polarization and accelerates growth in a host Siglec-E-dependent manner [PMID:34074677], while ST8SIA6 loss in antigen-presenting cells enhances macrophage and dendritic-cell activation and antitumor responses [PMID:35379746]. The same mechanism establishes peripheral immune tolerance: ectopic β-cell expression mitigates streptozotocin- and NOD-driven diabetes via Siglec-E engagement on islet macrophages and dampened dendritic-cell type-1 responses (reduced IL-12p35) [PMID:32350083, PMID:40759576], whereas ST8SIA6 deficiency produces gut immune dysregulation, heightened Th1/Th17 programs, and colitis susceptibility in a dosage-sensitive manner [PMID:42134318]. Unlike most sialyltransferases, ST8SIA6 localizes predominantly to the endoplasmic reticulum rather than the Golgi, though its pro-malignant activity in melanoma depends on the protein itself rather than on this ER localization [PMID:35390672].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins
- **partners:** CD24, CD43, CD45
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | ST8Sia6 overexpression in pancreatic β cells generates α2,8-disialic acid ligands for Siglec-E, engaging Siglec-E on islet-resident macrophages and mitigating hyperglycemia in the multiple low-dose streptozotocin model of diabetes. | PMID:32350083 | Journal of immunology |
| 2021 | High | ST8Sia6 generates α2,8-linked disialic acids that act as ligands for murine Siglec-E and human Siglec-7 and -9; ST8Sia6-expressing tumor cells (MC38 and B16-F10) showed faster growth and altered macrophage polarization toward M2 (including arginase upregulation), and these effects required host Siglec-E, establishing that ST8Sia6 inhibits antitumor immunity through Siglec-E engagement. | PMID:34074677 | Cancer immunology research |
| 2022 | High | ST8Sia6 knockout mice exhibited enhanced antitumor immunity with increased intratumoral macrophage and dendritic cell activation (including CD40 upregulation); the altered regulatory T cell phenotype in ST8Sia6 KO mice was not cell-intrinsic but depended on loss of ST8Sia6 in antigen-presenting cells, as shown by adoptive transfer. | PMID:35379746 | Journal of immunology |
| 2022 | Medium | ST8Sia6 localizes to the endoplasmic reticulum (ER) rather than the Golgi apparatus (unlike other sialyltransferases); upregulation of St8sia6 in melanoma B16 cells increased anchorage-independent cell growth, and this malignant phenotype was not dependent on its ER localization (swapping experiments with St8sia2 redirected it to Golgi without changing the phenotype) but depended on expression of the protein itself; the effect was not due to sialic acid cleavage. | PMID:35390672 | Biochemical and biophysical research communications |
| 2024 | Medium | ST8SIA6 directly sialylates CD24 in breast cancer cells, promoting CD24 localization to the cell membrane; correlation analysis identified ST8SIA6 as the key sialyltransferase affecting CD24 sialylation, and further biochemical investigation confirmed direct modification. | PMID:39791710 | Cells |
| 2025 | High | Ectopic expression of ST8Sia6 in β cells of NOD mice decreased spontaneous diabetes incidence by 90% and preserved β cell mass; protection was peripheral rather than central (autoreactive B and T cells were still present), and involved dampened type 1 immune response with reduced IL-12p35 in dendritic cells; transient ST8Sia6 expression was sufficient for lasting immune tolerance. | PMID:40759576 | The Journal of clinical investigation |
| 2025 | Medium | Expression of human ST8Sia6 in porcine endothelial cells increased α2,8-linked disialic acid presentation, enhanced Siglec binding on porcine cells, reduced complement activation, CTL-mediated killing, CD107a, perforin, and IFN-γ production, and induced ITIM signaling, indicating ST8Sia6-generated disialic acids suppress innate and adaptive immune effector mechanisms. | *(none)* | bioRxiv |
| 2026 | High | ST8Sia6-deficient mice spontaneously accumulate activated immune cells in the small intestine and exhibit enhanced sensitivity to DSS-induced colitis; ST8Sia6 KO T cells show altered glycosylation of CD43 and CD45, increased Th1 and pathogenic Th17 programs, and readily produce TNF-α; ST8Sia6-deficient immune and epithelial cells show increased CCL3, CCL4, and CCL5; heterozygous mice show an intermediate phenotype, indicating gut immune homeostasis is sensitive to ST8Sia6 dosage. | PMID:42134318 | Cell reports |

## Citations

- PMID:32350083
- PMID:34074677
- PMID:35379746
- PMID:35390672
- PMID:39791710
- PMID:40759576
- PMID:42134318
