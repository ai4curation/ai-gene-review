# RP1 (O49562, PDRP1) review notes

Provider deep research was not run (no deep-research key in this checkout). The review
was built from the UniProt record (O49562, PDRP1_ARATH), the GOA file, and the cached
primary papers.

## Function and evidence

RP1 is the chloroplast-stromal pyruvate, orthophosphate dikinase (PPDK) regulatory
protein of *Arabidopsis*. It is a single bifunctional enzyme controlling PPDK by
reversible phosphorylation of a regulatory threonine next to the PPDK active-site
histidine.

- It is a bifunctional protein kinase / phosphatase whose structure is a novel kinase
  fold (DUF299), unlike canonical Ser/Thr kinases
  [source: PMID:17996018 "reversible phosphorylation of an active-site Thr residue by the PPDK regulatory protein (RP), a most unusual bifunctional protein kinase (PK)/protein phosphatase (PP)"]
  and
  [source: PMID:17996018 "possess a novel, unprecedented Ser/Thr protein kinase primary structure"].
- Both kinase and phosphotransferase (dephosphorylating) activities are confirmed, and
  extensive mutagenesis maps a single bifunctional active site
  [source: PMID:21883547 "It is post-translationally modified by the PPDK regulatory protein (RP) that possesses both kinase and phosphotransferase activities."].

Two mechanistic peculiarities drive the review's actions:

1. **Kinase side (dark):** uses **ADP**, not ATP, as the phosphoryl donor, releasing AMP
   (RHEA:43692, EC 2.7.11.32). The InterPro IEA ATP-binding row is therefore an
   over-annotation; I replaced it with a `NEW` GO:0043531 ADP binding row (the UniProt
   `BINDING` feature annotates an ADP site at 269-276, and PMID:21883547 mutated residues
   there). The two `GO:0004672` protein-kinase rows become MODIFY→GO:0004674 (IDA, its own
   Ser/Thr evidence) and TOO_GENERAL (IBA, family node stops at protein kinase).
2. **Phosphatase side (light):** removes the regulatory phosphate by **phosphorolysis**
   (transfer to inorganic phosphate, forming PPi), not hydrolysis (RHEA:43696,
   EC 2.7.4.27). The IDA/IBA `GO:0004721` phosphoprotein phosphatase rows are therefore
   MODIFY to the phosphotransferase class
   [source: file:ARATH/RP1/RP1-uniprot.txt "Light exposure induces the phosphorolysis reaction that reactivates PPDK."].

## Gap check for the proposed term

Searched a local copy of `src/ontology/go-edit.obo` from go-ontology master commit
`1fa35227bdefa7b6f26e67eaf0385128196c864f` (2026-12-08T10:05:15Z; sha256 begins
`2fd018268ce87a14`), scanning every `[Term]` stanza.

| Query | Result |
|---|---|
| `RHEA:43696` (any field) | **0 hits** |
| `EC:2.7.4.27` (any field) | **0 hits** |
| `RHEA:43692` (the companion kinase reaction) | **0 hits** |
| `EC:2.7.11.32` (the companion kinase reaction) | **0 hits** |

Positive control (same script, same file):

| Control query | Result |
|---|---|
| `EC:2.7.9.1` (the PPDK enzyme this protein regulates) | GO:0050242 pyruvate, phosphate dikinase activity |

GO has no term for either half of the regulatory reaction. The hydrolytic GO:0004721
does not describe the phosphorolysis, and no phosphate-acceptor phosphotransferase child
names it. Proposed new term: *[pyruvate, phosphate dikinase]-phosphate phosphotransferase
activity*, parent GO:0016776 phosphotransferase activity, phosphate group as acceptor
(EC 2.7.4.-). The companion ADP-dependent kinase reaction (RHEA:43692, EC 2.7.11.32) is
also an unmapped GO gap; it is the kinase side (a different reaction, not this batch's
assigned RHEA:43696), so it is recorded here and in the proposal justification rather than
proposed in this PR.
