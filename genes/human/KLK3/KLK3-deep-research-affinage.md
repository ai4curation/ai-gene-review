---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/KLK3
affinage_run_date: 2026-06-10T02:59:49
uniprot_accession: P03952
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

# Affinage mechanistic annotation for KLK3 (human)

## Current model (mechanistic narrative)

KLK3 (PSA) is an androgen-regulated serine protease whose physiological role centers on semen coagulum liquefaction through hydrolysis of semenogelin substrates, a function shaped by adaptive evolution across primates [PMID:23204305, PMID:39878341]. Its transcription is driven by androgen receptor (AR) binding to androgen response elements in the proximal promoter; the G-158A SNP within AREI increases AR binding affinity and amplifies the androgen-induced transcriptional response, with the A allele conferring enhanced expression [PMID:17151093]. AR-mediated transactivation at the KLK3 locus is potentiated by the MRGBP–MRG15–TIP60 epigenetic complex, which is recruited to H3K4me1/3-marked AR binding regions where TIP60 acetylates histone variant H2A.Z, increasing AR occupancy and KLK3 expression [PMID:30076933]. KLK3 transcription is additionally driven downstream of TRβ signaling, alongside other AR target genes. At the protein level, the proteolytic activity of KLK3 is modulable by exogenous synthetic cyclic peptides that bind the protease domain and stimulate catalysis, with a disulfide bridge between terminal cysteines required for stimulatory activity [PMID:18627344, PMID:19967419]. Comparative enzymatic analysis of recombinant primate orthologs shows that catalytic efficiency has been tuned during evolution, with chimpanzee KLK3 exhibiting higher velocity and efficiency than human KLK3 [PMID:39878341]. An unusual alternatively spliced product, PSA-LM, sharing only the signal peptide with canonical PSA, is also expressed in prostatic secretory epithelium under androgen regulation [PMID:11834722].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-74160 Gene expression (Transcription)
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | Medium | The G-158A SNP in the KLK3 proximal promoter (within the androgen response element I, AREI) functionally increases binding of AREI to the androgen receptor and increases transcriptional response to androgens; the A allele confers enhanced AR-mediated transcription of KLK3. | PMID:17151093 | Carcinogenesis |
| 2002 | Medium | Unusual alternative splicing of KLK3 incorporating intronic sequences adjacent to exon 1 produces a novel protein (PSA-linked molecule, PSA-LM) that shares only the signal peptide with canonical PSA; PSA-LM is expressed in prostatic secretory epithelial cells and is androgen-regulated, like canonical KLK3. | PMID:11834722 | The Journal of biological chemistry |
| 2008 | Medium | Synthetic cyclic peptides were developed that specifically stimulate the proteolytic activity of KLK3 (PSA) in vitro, establishing that KLK3 enzymatic activity can be modulated by exogenous peptide binding; a distinct set of peptides specifically inhibits KLK2 activity without cross-reactivity. | PMID:18627344 | Biological chemistry |
| 2009 | Medium | Structure-activity relationship studies of the KLK3-stimulating peptide B-2 showed that the disulfide bridge between N- and C-terminal cysteines is required for activity; replacement with a γ-aminobutyric acid/aspartic acid cyclization mimic retained stimulatory activity at high concentrations and improved plasma stability and resistance to KLK3-mediated degradation. | PMID:19967419 | Amino acids |
| 2012 | Low | Molecular dynamics simulation of the KLK3 promoter -158G>A SNP showed that extra hydrophobic contacts caused by the methyl group on the mutated thymine (A allele) are the dominant factor stabilizing AR homodimer binding to the AREI element, changing the motion of recognition helix B from swaying to vibrating around an equilibrium position. | PMID:22877366 | Journal of biomolecular structure & dynamics |
| 2012 | Low | Comparative primate evolution analysis provided evidence that KLK3 has undergone adaptive evolution toward an expanded enzymatic spectrum with effect on hydrolysis of semen coagulum substrates; associations between mating system, semenogelins (SEMG1/2 repeat units), and functional KLK2/KLK3 copy number suggest coevolution between KLK3 and its substrates driven by sperm competition. | PMID:23204305 | Genome biology and evolution |
| 2018 | Medium | MRGBP promotes androgen receptor (AR)-mediated transactivation of KLK3 by interacting with MRG15 and TIP60; MRGBP is recruited to H3K4me1/3-marked AR binding regions at the KLK3 locus, where it promotes TIP60 recruitment and acetylation of histone variant H2A.Z, increasing AR occupancy and KLK3 expression. | PMID:30076933 | Biochimica et biophysica acta. Gene regulatory mechanisms |
| 2025 | High | Functional assays using recombinant primate KLK3 proteins showed that chimpanzee KLK3 has greater enzyme velocity and higher catalytic efficiency than human KLK3 and other ape orthologs; gorilla and gibbon possess a chimeric KLK2/KLK3 enzyme (from independent genomic deletions) with reduced efficiency; the reconstructed human-chimpanzee last common ancestor KLK3 has kinetics identical to modern humans. | PMID:39878341 | Evolution; international journal of organic evolution |
| 2025 | Medium | TRβ (thyroid hormone receptor beta) signaling drives AR target gene expression including KLK3/PSA; the TRβ-selective antagonist NH-3 downregulates AR and the AR target genes NKX3.1 and KLK3 in prostate cancer cells and reduces tumor size in xenograft models. | — | bioRxiv |

## Citations

- PMID:11834722
- PMID:17151093
- PMID:18627344
- PMID:19967419
- PMID:22877366
- PMID:23204305
- PMID:30076933
- PMID:39878341
