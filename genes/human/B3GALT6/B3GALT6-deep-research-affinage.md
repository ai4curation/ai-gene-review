---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GALT6
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q96L58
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

# Affinage mechanistic annotation for B3GALT6 (human)

## Current model (mechanistic narrative)

B3GALT6 encodes β1,3-galactosyltransferase 6 (β3GalT6), a Golgi enzyme that catalyzes addition of the third sugar (galactose) of the tetrasaccharide linkage region that connects glycosaminoglycan (GAG) chains to proteoglycan core proteins, and biallelic loss-of-function mutations abolish GAG priming activity and impair glycanation of decorin [PMID:23664118, PMID:23664117]. Because this linkage region is shared by both major GAG classes, β3GalT6 deficiency reduces synthesis of both chondroitin/dermatan sulfate and heparan sulfate, and the resulting loss of decorin-mediated regulation produces ultrastructural disorganization of dermal collagen fibrils [PMID:23664118, PMID:29931299]. The enzyme is required at a near-obligatory step, yet its activity is not absolute: in the absence of functional β3GalT6, GAG chains can still be initiated on an abbreviated trisaccharide linkage region lacking the β3GalT6-added galactose, a bypass observed in knockout zebrafish and in the urine of affected patients, and the loss is partially compensated by the downstream enzyme GlcAT-I [PMID:33363150, PMID:36101818, PMID:40857410]. Defective collagen maturation, including impaired glycosylation of collagen XII, further contributes to the altered connective-tissue structure and biomechanics seen on β3GalT6 loss [PMID:40857410]. Beyond connective tissue, β3GalT6-dependent heparan sulfate proteoglycan biosynthesis supports survival of dormant breast cancer residual tumor cells through a heparan sulfate/HS6ST1–6-O-sulfation–FGF1–FGFR2 signaling axis [PMID:38065100].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005794 Golgi apparatus, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-392499 Metabolism of proteins, R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | B3GALT6 encodes galactosyltransferase II (β3GalT6), which catalyzes the addition of the third sugar residue in the tetrasaccharide linkage region that connects glycosaminoglycan (GAG) chains to proteoglycan core proteins. Loss-of-function mutations in B3GALT6 cause a large decrease in GAG priming activity and impaired glycanation of decorin, as demonstrated in fibroblasts from affected individuals. | PMID:23664118, PMID:23664117 | American journal of human genetics |
| 2013 | High | β3GalT6 deficiency reduces both chondroitin/dermatan sulfate and heparan sulfate GAG levels, indicating the enzyme is required for synthesis of both major classes of GAGs. Dermal fibroblasts from patients showed ultrastructural abnormalities in collagen fibril organization consistent with impaired decorin-mediated collagen regulation. | PMID:23664118 | American journal of human genetics |
| 2018 | High | Biallelic B3GALT6 mutations reduce the amount of β3GalT6 protein and lead to a complete loss of galactosyltransferase activity, in turn causing deficient GAG synthesis and ultrastructural abnormalities in collagen fibril organization. | PMID:29931299 | Human molecular genetics |
| 2018 | Medium | Six of thirteen B3GALT6 pathogenic variants cause retention of the β3GalT6 protein in the endoplasmic reticulum, implicating ER-associated protein degradation (ERAD) as one pathogenic mechanism, while seven other variants (including p.Cys206Trp) allow normal protein trafficking. | PMID:29443383 | Clinical genetics |
| 2020 | High | CRISPR/Cas9-mediated b3galt6 knock-out zebrafish exhibit strong reduction in GAG content and disturbed collagen fibril organization across multiple tissues. Unexpectedly, LC-MS/MS analysis revealed a small amount of proteoglycans containing a trisaccharide (immature) linkage region in knock-out animals, indicating that GAG chain formation can proceed without the β3GalT6-added galactose residue, revealing a novel rescue/bypass mechanism. | PMID:33363150 | Frontiers in cell and developmental biology |
| 2022 | Medium | In urine of patients with biallelic B3GALT6 mutations, LC-MS/MS analysis of bikunin glycopeptides showed both canonical tetrasaccharide and non-canonical trisaccharide GAG linkage region modifications (in ~60/40 ratios), confirming that GAG chains can be initiated on an abbreviated trisaccharide linkage in vivo in the absence of functional β3GalT6. | PMID:36101818 | JIMD reports |
| 2022 | Low | A dominant B3GALT6 variant (R295C) causes subcellular mislocalization of the protein, whereas a frameshift variant (L170fs*268) shows normal Golgi localization but disrupts the catalytic galactosyltransferase domain, proposed to exert a dominant-negative effect by occupying the normal protein's Golgi position. | PMID:35734427 | Frontiers in genetics |
| 2023 | High | B3GALT6-mediated biosynthesis of heparan sulfate proteoglycans promotes dormant breast cancer residual tumor cell survival via a B3GALT6–heparan sulfate/HS6ST1–heparan 6-O-sulfation/FGF1–FGFR2 signaling axis. In vivo CRISPR-Cas9 screening identified B3GALT6 as a functional regulator of tumor cell fitness, and its loss reduced FGF signaling. | PMID:38065100 | Cancer cell |
| 2025 | Medium | Loss of β3GalT6 function is partially compensated by β1,3-glucuronosyltransferase 3 (GlcAT-I), the next enzyme in the GAG biosynthetic pathway. Additionally, impaired collagen maturation including defective glycosylation of collagen XII contributes to altered tissue structure and biomechanics in B3GALT6-mutant connective tissue. | PMID:40857410 | JCI insight |

## Citations

- PMID:23664117
- PMID:23664118
- PMID:29443383
- PMID:29931299
- PMID:33363150
- PMID:35734427
- PMID:36101818
- PMID:38065100
- PMID:40857410
