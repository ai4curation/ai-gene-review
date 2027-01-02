---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAHD1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8TBE0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BAHD1 (human)

## Current model (mechanistic narrative)

BAHD1 is a nuclear chromatin-repressive factor that nucleates heterochromatin and transcriptional silencing at Polycomb-regulated loci [PMID:19666599, PMID:33823544]. Its BAH domain directly reads the repressive histone mark H3K27me3, and this recognition is required to target BAHD1 to chromatin and to silence H3K27me3-demarcated Polycomb targets; disrupting the BAH–H3K27me3 interaction increases histone acetylation at these loci and is embryonic-lethal in mice [PMID:33823544]. Once recruited, BAHD1 assembles a multiprotein corepressor complex—directing HP1 to nuclear sites and recruiting MBD1, HDAC5, MIER1/MIER3, HDAC1/2, and PRC2—to drive histone deacetylation and formation of large H3K27me3-enriched heterochromatic domains, thereby repressing target genes including IGF2, ESR1, and PGR [PMID:19666599, PMID:26938916, PMID:33156908]. Through this activity BAHD1 governs developmental and metabolic programs, with Bahd1 knockout causing placental growth restriction and altered steroid/lipid metabolism [PMID:26938916], and it represses interferon-stimulated genes downstream of IFN-λ, an immune silencing function antagonized by direct binding of the Listeria nucleomodulin LntA, which contacts BAHD1 via a dilysine motif to block its recruitment to ISG loci [PMID:21252314, PMID:24449750]. BAHD1 abundance is controlled by FBXO11-mediated ubiquitin-proteasomal degradation, which during erythroid maturation clears BAHD1 from bivalent promoters to permit GATA1 recruitment and erythroid gene activation [PMID:33156908].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0042393 histone binding, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System
- **partners:** HP1, MBD1, HDAC5, MIER1, MIER3, HDAC1, PRC2, FBXO11
- **complexes:** BAHD1 chromatin-repressive complex, PRC2 (associated)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | BAHD1 is a nuclear heterochromatinization factor that interacts with HP1, MBD1, HDAC5, and the transcription factor SP1. Overexpression directs HP1 to specific nuclear sites, promotes formation of large heterochromatic domains enriched in H3K27me3 and lacking acetyl-H4. The BAH domain is required for BAHD1 colocalization with H3K27me3. BAHD1 represses target genes (including IGF2) by recruiting MBD1 and HDAC5 to CpG-rich promoters. | PMID:19666599 | Proceedings of the National Academy of Sciences of the United States of America |
| 2011 | High | The secreted Listeria monocytogenes virulence factor LntA targets BAHD1 in the host cell nucleus. The BAHD1-chromatin-associated complex represses interferon-stimulated genes (ISGs) downstream of IFN-λ; LntA prevents BAHD1 recruitment to ISG loci and thereby stimulates their expression, modulating IFN-λ-mediated immune response. | PMID:21252314 | Science (New York, N.Y.) |
| 2014 | High | LntA inhibits BAHD1 through a direct protein–protein interaction: a dilysine motif (K180/K181) in the elbow region of LntA contacts a central proline-rich region of BAHD1. Mutation of K180/K181 abolishes LntA recruitment to BAHD1-associated nuclear foci and abrogates LntA-mediated stimulation of interferon responses during infection. Crystal structure of the K180D/K181D mutant at 2.2-Å resolution reveals redistribution of surface charges near a groove implicated in target recognition. | PMID:24449750 | mBio |
| 2016 | High | BAHD1 forms a multiprotein chromatin-repressive complex containing MIER1, MIER3, histone deacetylases (HDAC1/2), and methyltransferases. MIER proteins are novel BAHD1 partners; BAHD1-MIER interaction acts as a hub for these epigenetic regulators. BAHD1 and MIER1/3 repress estrogen receptor ESR1 and progesterone receptor PGR gene expression, and BAHD1 overexpression increases MIER1 enrichment on the inactive X chromosome. Bahd1 knockout in mice causes placental growth restriction, hypocholesterolemia, hypoglycemia, and altered steroid/lipid metabolism gene expression. | PMID:26938916 | PLoS genetics |
| 2021 | High | The BAH domain of BAHD1 directly reads H3K27me3; this interaction is required for overall BAHD1 targeting to chromatin and for optimal repression of H3K27me3-demarcated Polycomb target genes. Point mutations disrupting BAH–H3K27me3 binding lead to increased histone acetylation at Polycomb targets. Mice carrying the H3K27me3-interaction-defective Bahd1BAH mutation show marked embryonic lethality. | PMID:33823544 | Nucleic acids research |
| 2021 | High | The E3 ubiquitin ligase FBXO11 targets BAHD1 for proteolysis during erythroid maturation. BAHD1 is an H3K27me3 reader that recruits transcriptional corepressors and physically interacts with PRC2. Loss of FBXO11 causes BAHD1 accumulation at bivalent gene promoters, preventing GATA1 recruitment and blocking erythroid gene activation. Depletion of either BAHD1 or PRC2 restores erythroid gene expression in FBXO11-/- cells. | PMID:33156908 | Blood |
| 2015 | Medium | BAHD1 overexpression in HEK293 cells induces de novo DNA methylation at autosomes (predominantly at satellites, interspersed repeats, and intergenic regions) and causes hypomethylation on the X chromosome (at gene bodies and enhancers), organized in large chromosomal domains overlapping lamina-associated domains, linking BAHD1-mediated heterochromatin formation to DNA methylation patterning. | PMID:26648976 | Frontiers in genetics |
| 2024 | Medium | BAHD1 contributes to heterochromatin compaction (H3K9me3 and H3K27me3) in radioresistant cancer cells; siRNA knockdown of BAHD1 preferentially reduces H3K9me3 and H3K27me3 in radioresistant but not wild-type cells, reverses radioresistance in clonogenic assays, and reduces DNA double-strand break repair. | PMID:39719436 | Cell death & disease |

## Citations

- PMID:19666599
- PMID:21252314
- PMID:24449750
- PMID:26648976
- PMID:26938916
- PMID:33156908
- PMID:33823544
- PMID:39719436
