---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/STS
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: P08842
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for STS (human)

## Current model (mechanistic narrative)

STS encodes a microsomal steroid sulfatase that catalyzes the hydrolytic desulfation of steroid sulfates, a reaction central to local control of active steroid availability [PMID:3032454]. The full-length human cDNA, when expressed in heterologous cells, is sufficient to confer steroid sulfatase enzymatic activity, establishing that the cloned coding sequence encodes the catalytic enzyme [PMID:3032454], and the mouse and rat orthologs independently reconstitute activity in STS-negative cells, confirming conserved function across mammals [PMID:8673109, PMID:8662223]. In the human temporal lobe, STS protein is expressed in cortical neurons and Cajal-Retzius cells and desulfates DHEAS to DHEA in tissue lacking the enzymes for de novo DHEAS synthesis, defining a local neurosteroid-activating role [PMID:15056284]. The functional gene maps to Xp22.3, and complete deletions of the gene that abolish enzymatic activity are the predominant molecular cause of X-linked ichthyosis (steroid sulfatase deficiency) [PMID:3032454].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1987 | High | Human STS encodes a microsomal enzyme that catalyzes steroid sulfate hydrolysis; full-length cDNA clones containing the entire coding sequence were isolated, sequenced, and expressed in heterologous cells, conferring enzymatic activity and confirming the coding sequence is sufficient for function. | PMID:3032454 | Cell |
| 1987 | High | The functional STS gene maps to Xp22.3-Xpter; a pseudogene is present on Yq, suggesting a recent pericentric inversion. Absence of STS enzymatic activity (steroid sulfatase deficiency/X-linked ichthyosis) is caused predominantly by complete gene deletions (8 of 10 patients studied). | PMID:3032454 | Cell |
| 1996 | High | The mouse Sts cDNA (63% similar to human STS) was cloned using a degenerate RT-PCR approach; transfection of STS-negative A9 cells with mouse Sts cDNA restored STS enzymatic activity, confirming functional orthology. Mouse Sts maps to the distal pseudoautosomal region (PAR) of sex chromosomes. | PMID:8673109 | Nature genetics |
| 1996 | High | Rat Sts cDNA was cloned; transfection of rat Sts into STS-negative A9 cells conferred STS activity. Unlike mouse Sts (pseudoautosomal), rat Sts is not pseudoautosomal and is subject to X-inactivation; the rat gene spans only 8.2 kb compared to >146 kb for human STS. | PMID:8662223 | Mammalian genome |
| 1986 | High | The murine steroid sulfatase (Sts) locus is not subject to dosage compensation (X-inactivation) in most contexts; clonal analysis in heterozygous females showed that both X chromosomes contribute to STS activity, and XO females had only slightly lower STS than XX females, though sex-reversed XX Sxr males showed female-level STS suggesting incomplete escape from inactivation. | PMID:3464202 | American journal of human genetics |
| 2004 | Medium | STS (steroid sulfatase) is expressed and enzymatically active in human temporal lobe neurons; the enzyme desulfates DHEAS to DHEA (confirmed by enzymatic activity assays on tissue biopsies), and immunohistochemistry localized STS protein to cortical neurons and Cajal-Retzius cells. No DHEA de novo biosynthesis enzymes (17α-hydroxylase/C17-20-lyase or hydroxysteroid sulfotransferase) were detected, indicating the temporal lobe can desulfate but not synthesize DHEAS. | PMID:15056284 | Journal of neurochemistry |
| 1989 | Medium | In mice, the Sts locus on the distal X chromosome can be subject to X-inactivation (unlike in humans where STS escapes X-inactivation); XX females had STS levels only ~20% higher than XO females, and castration of males did not reduce STS levels, ruling out sex hormone differences as explanation. | PMID:2767429 | Genetical research |
| 1995 | Medium | ANT3 and STS both map to an autosome in prosimian lemurs, while being X-linked or pseudoautosomal in higher primates; comparative in situ hybridization data suggest an autosome-to-X/Y translocation after simian radiation placed these genes on the sex chromosomes, with STS subsequently becoming X-specific via pericentric Y inversion and mutational inactivation of the Y allele. | PMID:7814020 | Human genetics |
| 2010 | Low | In mouse brain, STS activity is functionally linked to aggression behavior via steroid sulfate metabolism; high STS concentrations correlate with attack behavior initiation, and injection of the STS substrate DHEAS increases attack behavior. Gene expression analysis of steroid biosynthesis pathway genes revealed that increased sulfotransferase activity in attacking males counterbalances Sts de-sulfating activity. | PMID:20155394 | Behavior genetics |

## Citations

- PMID:15056284
- PMID:20155394
- PMID:2767429
- PMID:3032454
- PMID:3464202
- PMID:7814020
- PMID:8662223
- PMID:8673109
