---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASB15
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WXK1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASB15 (human)

## Current model (mechanistic narrative)

ASB15 is a skeletal muscle-enriched ankyrin repeat and SOCS box protein that promotes protein synthesis and muscle fiber growth while restraining early myoblast differentiation [PMID:16424087]. In C2C12 myoblasts its overexpression raises protein synthesis and enlarges muscle fiber area in vivo, and its two domains carry distinct activities: the ankyrin repeat domain limits protein degradation while the SOCS box is required for normal differentiation, its deletion causing aberrant differentiation and cell detachment [PMID:16424087]. ASB15 exerts its block on differentiation predominantly through the PI3K/Akt axis—overexpression lowers both phospho-Akt and phospho-ERK1/2, but only PI3K/Akt activation by IGF-I rescues differentiation while ERK1/2 inhibition does not, and PI3K/Akt inhibition phenocopies ASB15 overexpression [PMID:18641171]. Genetic knockout of Asb15 in mice leaves spermatogenesis, sperm quality, and fertility intact, with only minor phenotypic overlap with ASB17, indicating it is dispensable for male reproduction [PMID:36398235]. Beyond these muscle and reproductive findings, the molecular targets engaged by the SOCS box and ankyrin domains have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** *(none)*
- **pathway (Reactome):** *(none)*
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | Medium | ASB15 overexpression in C2C12 myoblasts increased protein synthesis by ~34% and delayed differentiation, while in vivo ectopic expression increased skeletal muscle fiber area; deletion of the ankyrin repeat domain (ASB15-Ank) increased protein degradation, and deletion of the SOCS box (ASB15-SOCS) caused abnormal differentiation and cell detachment, demonstrating domain-specific roles in protein turnover and muscle cell development. | PMID:16424087 | American journal of physiology. Regulatory, integrative and comparative physiology |
| 2008 | Medium | ASB15 overexpression in C2C12 myoblasts decreased phosphorylation of both ERK1/2 (MAPK) and Akt despite inhibiting differentiation; ERK1/2 pathway inhibition (U0126) could not overcome the ASB15-mediated block in differentiation, whereas IGF-I (a PI3K/Akt activator) partially rescued differentiation in ASB15-overexpressing cells and PI3K/Akt inhibition (LY294002) phenocopied ASB15 overexpression, indicating ASB15 regulates early myoblast differentiation predominantly through the PI3K/Akt signaling pathway. | PMID:18641171 | Journal of animal science |
| 2004 | Low | ASB15 mRNA abundance in skeletal muscle decreased after administration of the beta-adrenergic receptor agonist clenbuterol (at 12 and 24 h post-injection) but was not altered by trenbolone acetate or growth hormone, linking ASB15 expression to beta-adrenergic signaling in skeletal muscle. | PMID:14645738 | Physiological genomics |
| 2022 | Medium | CRISPR/Cas9 knockout of Asb15 in mice did not impair spermatogenesis, sperm quality, or fertility; Asb15/Asb17 double-knockout mice also showed normal fertility except for an increase in giant cells in testicular tubules, indicating ASB15 is individually dispensable for spermatogenesis but may share minor redundant function with ASB17. | PMID:36398235 | American journal of translational research |
| 2005 | Low | In silico characterization established that the human ASB15 protein contains seven N-terminal/central ankyrin repeats and a C-terminal SOCS box motif, encoded by a 12-exon gene; high amino acid identity (88–99%) was found across human, chimpanzee, bovine, canine, and murine orthologs. | PMID:16012773 | International journal of molecular medicine |

## Citations

- PMID:14645738
- PMID:16012773
- PMID:16424087
- PMID:18641171
- PMID:36398235
