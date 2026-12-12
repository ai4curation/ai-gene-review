---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARR3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P36575
self_evaluation_pairwise: win
faith_pct: 80.0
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

# Affinage mechanistic annotation for ARR3 (human)

## Current model (mechanistic narrative)

ARR3 (cone arrestin) is a cone photoreceptor protein required for normal cone phototransduction, and its loss causes X-linked female-limited early-onset high myopia (Myopia-26) [PMID:27829781, PMID:39420435]. Heterozygous loss-of-function mutations — missense, nonsense, and splicing variants — produce an unusual inheritance pattern in which heterozygous females are affected while hemizygous males are spared, with disease arising through protein loss via nonsense-mediated mRNA decay or aberrant splicing that introduces premature termination codons [PMID:27829781, PMID:34966409, PMID:38517428]. ARR3 deficiency directly impairs cone function, evidenced by reduced light-adapted and flicker ERG amplitudes that are not secondary to eye elongation [PMID:39420435]. The female-limited mechanism is explained by X-chromosome inactivation, which generates a mosaic of ARR3-expressing and ARR3-deficient cones, with skewed inactivation correlating with phenotypic severity [PMID:36769483]. In knock-in mouse and knockout rat models, this cone mosaicism shifts cone subtype proportions and alters Pde6h expression in M/S cones, a phototransduction perturbation proposed to generate retinal defocus-like signals that drive myopia [PMID:41493082].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity
- **localization:** GO:0005929 cilium
- **pathway (Reactome):** R-HSA-9709957 Sensory Perception
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | Medium | Heterozygous loss-of-function mutations in ARR3 (p.Ala298Asp, p.Arg100*, p.Leu80Pro) cause X-linked female-limited early-onset high myopia, with all heterozygous females affected but hemizygous males unaffected, establishing an unusual anti-X-linked inheritance pattern linked to ARR3 dysfunction. | PMID:27829781 | Molecular vision |
| 2021 | Medium | A nonsense mutation in ARR3 (c.569C>G, p.S190*) undergoes nonsense-mediated mRNA decay, establishing that loss of ARR3 protein via NMD is a pathogenic mechanism for high myopia. | PMID:34966409 | Frontiers in genetics |
| 2024 | Medium | Two novel ARR3 splicing variants (c.39+1G>A and c.100+4A>G) cause aberrant splicing and introduction of premature termination codons, confirmed by minigene assay, establishing a splicing-loss-of-function mechanism for ARR3-associated early-onset high myopia. | PMID:38517428 | Investigative ophthalmology & visual science |
| 2024 | Medium | Cone dysfunction (reduced light-adapted ERG a- and b-wave amplitudes by ~35%, and flicker ERG by ~55%) in ARR3 mutation carriers is specifically linked to ARR3 mutation and is not a secondary consequence of eye elongation, indicating ARR3 is required for normal cone phototransduction. | PMID:39420435 | Orphanet journal of rare diseases |
| 2026 | High | In heterozygous Arr3 knock-in mice and Arr3 knockout rats, mosaic Arr3 expression in cone outer segments (predominantly red/green opsin-positive cones) leads to shifts in cone subtype proportions (reduced M/S cones, increased S cones) and altered expression of Pde6h specifically in M/S cones, suggesting that ARR3 deficiency disrupts phototransduction via a cone-mosaic mechanism that may generate retinal defocus-like signals driving myopia development. | PMID:41493082 | Zoological research |
| 2023 | Medium | X-chromosome inactivation in heterozygous females creates a mosaic of ARR3-expressing and ARR3-deficient cone cells, and skewed X-inactivation correlates with phenotypic severity, explaining the variable expressivity in ARR3-associated myopia. | PMID:36769483 | Journal of clinical medicine |

## Citations

- PMID:27829781
- PMID:34966409
- PMID:36769483
- PMID:38517428
- PMID:39420435
- PMID:41493082
