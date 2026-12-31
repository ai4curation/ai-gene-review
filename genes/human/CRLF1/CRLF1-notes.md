# CRLF1 (human, UniProt O75462) — review notes

Reviewed 2026-12-23. Status DRAFT. All 47 GOA rows reviewed; rows sharing a term share a verdict
(bare protein-binding rows split by partner).

## What the gene is

A secreted, membrane-anchorless member of the type I cytokine receptor family that chaperones the
secretion of CLCF1 [source: PMID:10966616 "CLF expression was required for CLC secretion, and the complex acted only on cells expressing functional CNTF receptors."].
Structure: [source: PMID:36930708 "CLCF1 sites 2 and 3 are engaged by two CRLF1 molecules analogous to how they are engaged by gp130 and LIFR in the CLCF1 signaling complex."]
and [source: PMID:36930708 "However, our structure of the CRLF1-CLCF1-CNTFRα complex shows that CLRF1 does not contact CNTFRα directly, and CNTFRα is not required for CLCF1-mediated CRLF1 dimerization."].
Also pairs with IL-27 p28 (PMID:19933857).

## Sources and limits

- `CRLF1-uniprot.txt` (including its CAUTION on the structure); all 8 GOA PMIDs cached (full text
  for PMID:26858303 and 36930708; the rest abstract-only).
- Reactome R-HSA-6783530 and R-HSA-6783556 read with `git show` (not quoted). R-HSA-5696490,
  6783670, 8950504 and 8950731 not cached; titles left as placeholders, so the compartment behind
  the two cytosol rows could not be checked.
- No PANTHER tree; no provider deep research; no extra PubMed searches.

## Decisions

- Core: protein carrier activity in protein secretion and cytokine binding (CLCF1), in the
  CRLF-CLCF1 complex, extracellular.
- IBA cytokine receptor activity, external side of plasma membrane and signalling receptor complex
  MARK_AS_OVER_ANNOTATED: soluble secreted protein; CLCF1 must leave CRLF1 to engage gp130/LIFR.
- Reactome cytosol (x2) MARK_AS_OVER_ANNOTATED: signal-peptide protein; events not readable.
- Protein binding with CLCF1 or IL-27 p28 MODIFY to cytokine binding; CNTFR-only (no direct contact
  in the structure) and SORL1 rows REMOVE.
- Cytokine activity, CNTF receptor binding (contributes_to), signalling, proliferation and neuron
  survival rows KEEP_AS_NON_CORE: CRLF1 is the carrier, CLCF1 the receptor-binding cytokine.

## Source defects

- PMID:15034937 (p60TRP) is the reference for a CRLF1-CLCF1 cytokine-binding IPI; its abstract does
  not mention CRLF1. Candidate miscitation, query only (full text not read).
