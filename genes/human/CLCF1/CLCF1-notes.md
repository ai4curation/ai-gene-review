# CLCF1 (human, UniProt Q9UBD9) — review notes

Reviewed 2026-12-23. Status DRAFT. All 68 GOA rows reviewed.

## What the gene is

Cardiotrophin-like cytokine factor 1 (CLC, NNT-1/BSF-3), a secreted IL-6-family cytokine and the
second ligand of the CNTF receptor. It binds CNTFRalpha by site 1
[source: PMID:15272019 "For site 1, the most crucial residues involved in the interaction are Trp67, Arg170, and Asp174, which interact with CNTFRalpha."],
needs CRLF1 or soluble CNTFR for efficient secretion
[source: PMID:10966616 "CLF expression was required for CLC secretion, and the complex acted only on cells expressing functional CNTF receptors."],
and is a gp130 activator with B-cell stimulating activity
[source: PMID:10500198 "NNT-1/BSF-3 is a gp130 activator with B-cell stimulating capability."].

## Sources and limits

- `CLCF1-uniprot.txt`; all 10 GOA PMIDs cached (full text for PMID:29507344 and 36930708; others
  abstract-only).
- Reactome R-HSA-6783530 and R-HSA-6783556 read with `git show` (not quoted); R-HSA-5696490 and
  R-HSA-6783670 not cached (placeholder titles).
- QuickGO label checks for GO:0034185, GO:0071813, GO:0002639, GO:0048295. Note QuickGO's current
  label for GO:0048295 ends "isotypes"; the GOA label in the stub was left as is.
- No PANTHER tree; no provider deep research; no extra PubMed searches. Mouse-transferred B-cell,
  IgE switching and astrocyte rows were not re-read at MGI (unreachable).

## Decisions

- Core: CNTF receptor binding and cytokine activity, extracellular, in cytokine-mediated (JAK-STAT)
  signalling; CRLF-CLCF1 and CNTFR-CLCF1 complexes; neuron survival accepted.
- GO:0005102 signaling receptor binding: the CNTFR-partner row MODIFY to GO:0005127; the
  CRLF1-partner row MARK_AS_OVER_ANNOTATED (CRLF1 is a non-signalling chaperone). This leaves a
  same-term consistency warning, kept deliberately because the two rows' evidence differs.
- Protein binding: CNTFR partners MODIFY to GO:0005127; APOE MODIFY to GO:0034185 apolipoprotein
  binding (PMID:29507344); CRLF1-only partners REMOVE (captured by the complex rows).
- Cell surface receptor signaling pathway (ISS) TOO_GENERAL.
- Mouse-transferred immune and astrocyte processes, growth factor activity and proliferation
  KEEP_AS_NON_CORE.
- No source defects.
