---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALT6
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9UBX8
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

# Affinage mechanistic annotation for B4GALT6 (human)

## Current model (mechanistic narrative)

B4GALT6 is a β-1,4-galactosyltransferase that acts as a lactosylceramide (LacCer) synthase, transferring galactose from UDP-galactose to glucosylceramide as the committed first step of ganglioside biosynthesis [PMID:23882130]. It functions redundantly with its dominant paralog B4GALT5: single knockout of either gene reduces CNS LacCer synthase activity by roughly half, while combined loss completely abolishes LacCer synthase activity and major brain gangliosides, producing severe defects in neuronal maturation, perineuronal net formation, axonal outgrowth, myelination, and early lethality [PMID:23882130, PMID:30114188]. Beyond its biosynthetic role, the LacCer it generates in astrocytes drives neuroinflammation: it acts in autocrine fashion to activate transcriptional programs promoting neurodegeneration and non-cell-autonomously controls innate immune cell recruitment through CCL2 and GM-CSF production, such that inhibiting LacCer synthesis suppresses CNS innate immunity and neurodegeneration [PMID:25216636]. By consuming the glucosylceramide pool, B4GALT6 also limits CD1d-mediated lipid antigen presentation, restraining iNKT cell activation in adipocytes [PMID:31051284], and modulates downstream GM3 ganglioside levels that influence anchorage-independent growth via the PI3K/Akt/mTOR axis [PMID:21518140].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-168256 Immune System
- **partners:** B4GALT5, A4GALT
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | B4GALT6 (β4GalT-6) encodes a lactosylceramide (LacCer) synthase that transfers galactose from UDP-galactose to glucosylceramide; however, B4galt6 knockout mice showed nearly normal LacCer synthase activity and glycosphingolipid composition, whereas silencing of B4galt5 caused marked reduction in LacCer synthase activity, indicating that β4GalT-5 is the dominant enzyme for LacCer biosynthesis and β4GalT-6 plays a secondary/auxiliary role. | PMID:23882130 | Glycobiology |
| 2018 | High | Both B4galt5 and B4galt6 together encode the full LacCer synthase activity in the CNS: double knockout (DKO) of B4galt5 (conditional, Nestin-Cre) and B4galt6 completely abolished LacCer synthase activity and major brain gangliosides, whereas single knockouts each reduced activity by ~50%. Loss of both enzymes caused severe impairment of neuronal maturation, perineuronal net formation, axonal formation, and myelination, and DKO mice died by 4 weeks of age. | PMID:30114188 | PLoS genetics |
| 2014 | High | B4GALT6-synthesized LacCer in astrocytes acts in an autocrine manner to drive transcriptional programs promoting neurodegeneration during chronic CNS inflammation (EAE model), and in a non-cell-autonomous manner controls microglial and monocyte recruitment/activation by regulating CCL2 and GM-CSF production respectively. Inhibition of LacCer synthesis suppressed CNS innate immunity and neurodegeneration. | PMID:25216636 | Nature medicine |
| 2019 | Medium | B4GALT6 (along with B4GALT5) converts glucosylceramide into lactosylceramide in adipocytes, thereby reducing the pool of glucosylceramide available for CD1d-mediated lipid antigen presentation to iNKT cells. shRNA knockdown of either B4GALT5 or B4GALT6 increased iNKT cell activation, with B4GALT5 being dominant for cellular lactosylceramide production. | PMID:31051284 | Biochimica et biophysica acta. Molecular and cell biology of lipids |
| 2011 | Medium | B4galt6 modulates cellular GM3 ganglioside levels: overexpression of B4galt6 sense or antisense cDNA altered GM3 content in B16 melanoma cells, and GM3 was shown to suppress anchorage-independent growth via upregulation of Ly-GDI (Rho GDI beta) through the PI3K/Akt/mTOR pathway. | PMID:21518140 | Cancer science |
| 2023 | Medium | B4GALT5 and B4GALT6 both function as lactosylceramide synthases, transferring galactose from UDP-galactose to glucosylceramide; a novel sensitive assay using deuterated glucosylceramide as acceptor substrate and LC-MS/MS detection was validated and shown to detect LacCer synthase activity in samples where the classical radiochemical method failed (human dermal fibroblasts). | PMID:36982367 | International journal of molecular sciences |
| 2024 | Low | A4GALT can form heterodimers with B4GALT6 (and B4GALT5) in cells, as detected by NanoBiT protein-protein interaction assay in HEK293T and CHO-Lec2 cells; however, the A4GALT-B4GALT5 heterodimer showed higher AlphaFold prediction confidence than the A4GALT-B4GALT6 heterodimer, suggesting B4GALT5 is a preferred dimerization partner for A4GALT. | PMID:39111055 | Biochemical and biophysical research communications |

## Citations

- PMID:21518140
- PMID:23882130
- PMID:25216636
- PMID:30114188
- PMID:31051284
- PMID:36982367
- PMID:39111055
