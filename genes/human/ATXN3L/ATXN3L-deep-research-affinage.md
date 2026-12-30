---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN3L
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9H3M9
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 4
citation_count: 4
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATXN3L (human)

## Current model (mechanistic narrative)

ATXN3L is a Josephin-family cysteine protease deubiquitinating enzyme whose isolated Josephin domain cleaves ubiquitin substrates substantially more efficiently than its paralog ataxin-3, with a 2.6 Å crystal structure showing that ATXN3L and ataxin-3 engage ubiquitin via distinct, overlapping sites and that three residues account for the catalytic difference, since transplanting them into ataxin-3 raises its activity to ATXN3L levels [PMID:21118805]. Functionally, ATXN3L acts as the deubiquitinase that stabilizes the transcription factor KLF5: it binds KLF5 directly, removes its ubiquitin, and prevents proteasomal degradation, and its knockdown reduces KLF5 levels and breast cancer cell proliferation [PMID:26079537]. ATXN3L also restrains the PTEN/PI3K axis by repressing PTEN and PTENP1 transcription in non-small-cell lung cancer cells, with depletion inducing PTEN transcript, lowering Akt phosphorylation, and reducing viability [PMID:24292675], and it is required for HGF/Met-induced epithelial cell scattering at a post-receptor step, since its loss disrupts cell motility and cell-cell contacts without impairing receptor, PI3K, or MAPK activation [PMID:19699092].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-162582 Signal Transduction
- **partners:** KLF5
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | The ATXN3L Josephin domain is a significantly more efficient deubiquitinating enzyme than the ataxin-3 Josephin domain despite 85% sequence identity. Crystal structure (2.6 Å) of the ATXN3L Josephin domain in complex with ubiquitin revealed that ataxin-3 and ATXN3L bind ubiquitin in different, overlapping sites. Introduction of only three ATXN3L-corresponding residues into ataxin-3 was sufficient to increase ataxin-3 catalytic activity to ATXN3L levels, identifying specific residues that restrain ataxin-3 DUB activity. | PMID:21118805 | The Journal of biological chemistry |
| 2015 | Medium | ATXN3L directly binds to and deubiquitinates KLF5 (Krüppel-like factor 5), decreasing KLF5 ubiquitination and thus preventing its proteasomal degradation. Knockdown of ATXN3L inhibits breast cancer cell proliferation partially through reduction of KLF5 levels, establishing ATXN3L as the DUB responsible for KLF5 protein stability. | PMID:26079537 | Oncotarget |
| 2013 | Medium | siRNA depletion of ATXN3L in non-small-cell lung cancer cells induces PTEN and PTENP1 transcript expression, indicating ATXN3L represses PTEN transcription. This effect is not mediated through altered PTEN protein stability, but rather at the transcriptional level, as PTEN induction by ATXN3L depletion is sufficient to downregulate Akt phosphorylation and PI3K signaling. | PMID:24292675 | Oncogene |
| 2009 | Medium | siRNA knockdown of ATXN3L in A549 epithelial cells results in loss of cell-cell contacts even in the absence of HGF but causes defective cell motility, indicating ATXN3L is required for HGF-induced cell scattering downstream of Met receptor activation. This phenotype occurs without defective receptor, PI3K, or MAPK activation, placing ATXN3L function at a post-receptor signaling step. | PMID:19699092 | Current biology : CB |

## Citations

- PMID:19699092
- PMID:21118805
- PMID:24292675
- PMID:26079537
