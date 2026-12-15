---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP13A5
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q4VNC0
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 3
citation_count: 3
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP13A5 (human)

## Current model (mechanistic narrative)

ATP13A5 is a member of the P5 subfamily of P-type ATPases whose expression is restricted in mice to brain and stomach, distinguishing it from the ubiquitously expressed ATP13A1-3 [PMID:15381061]. It displays the defining biochemical hallmark of P-type ATPases—autophosphorylation, a step required for substrate transport—and localizes to overlapping compartments of the endosomal system, consistent with a polytopic membrane protein bearing multiple transmembrane helices [PMID:29505581]. It does not complement loss of the yeast P5A ATPase SPF1 or the P5B ATPase YPK9, indicating its transport activity is not functionally interchangeable with those orthologs [PMID:29505581]. Within the CNS, ATP13A5 marks pericytes specifically (and not peripheral-organ pericytes), with expression emerging around embryonic day 15 and expanding along the developing cerebrovasculature [PMID:39261008]. The transported substrate of ATP13A5 has not been identified in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity
- **localization:** GO:0005768 endosome
- **pathway (Reactome):** *(none)*
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | Medium | ATP13A5 (mouse Atp13a5) was identified as a member of the P5 subfamily of P-type ATPases; its mRNA expression was found to be restricted to brain and stomach in mice, unlike the ubiquitously expressed Atp13a1-3. | PMID:15381061 | Biochemical and biophysical research communications |
| 2018 | Medium | ATP13A5 undergoes autophosphorylation (a hallmark P-type ATPase property required for substrate transport), localizes to overlapping compartments of the endosomal system (consistent with 10 transmembrane helices), and is unable to complement loss of either the yeast P5A ATPase SPF1 or the P5B ATPase YPK9. | PMID:29505581 | PloS one |
| 2024 | High | Atp13a5 is specifically expressed in CNS pericytes (but not peripheral organ pericytes) and begins to appear around embryonic day 15, expanding along the cerebrovasculature; a knock-in Cre/tdTomato model confirmed reliable labeling of CNS pericytes including spinal cord and retina. | PMID:39261008 | The Journal of neuroscience |

## Citations

- PMID:15381061
- PMID:29505581
- PMID:39261008
