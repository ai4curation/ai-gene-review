---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ANTKMT
affinage_run_date: 2026-06-09T22:02:43
uniprot_accession: Q9BQD7
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 1
citation_count: 1
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ANTKMT (human)

## Current model (mechanistic narrative)

ANTKMT (FAM173A) is a mitochondria-localized lysine methyltransferase that controls the post-translational modification state of the adenine nucleotide translocase and thereby tunes mitochondrial respiration [PMID:31213526]. It is targeted to mitochondria via a noncanonical targeting sequence that is only partially cleaved, leaving it retained in the mature protein, and it constitutively trimethylates the ANT2 and ANT3 isoforms of adenine nucleotide translocase at Lys-52 [PMID:31213526]. This modification depends strictly on ANTKMT catalytic activity: knockout abolishes ANT trimethylation and complementation with an enzyme-dead variant fails to restore it [PMID:31213526]. Loss of ANTKMT, and hence loss of ANT Lys-52 trimethylation, increases mitochondrial respiration, linking this methyltransferase to control of mitochondrial energy metabolism [PMID:31213526]. Beyond [PMID:31213526], no further mechanistic detail has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** SLC25A5, SLC25A6
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2019 | High | FAM173A (ANTKMT) localizes to mitochondria via a noncanonical targeting sequence that is partially retained in the mature protein, and functions as a lysine-specific methyltransferase that trimethylates adenine nucleotide translocase (ANT) isoforms ANT2 and ANT3 at Lys-52. Knockout of FAM173A abrogates this methylation, and complementation with enzyme-dead FAM173A fails to restore it, demonstrating that catalytic activity is required. FAM173A-deficient cells display increased mitochondrial respiration compared to proficient cells. | PMID:31213526 | The Journal of biological chemistry |

## Citations

- PMID:31213526
