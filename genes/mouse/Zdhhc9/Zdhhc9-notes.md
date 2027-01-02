# Mouse Zdhhc9 (P59268) review notes

Reviewed 2026-12-23 in the inflammasome batch, because ZDHHC9 is the second gasdermin-D palmitoyltransferase beside
ZDHHC5. No provider deep-research file was present; PANTHER was unreachable, so there is no `Zdhhc9-phylo.yaml` and no
node placement is asserted.

## What the gene is

An ER/Golgi-membrane DHHC acyltransferase that, with GOLGA7/GCP16, is *the* RAS palmitoyltransferase
[source: PMID:38182928 "Palmitoylation of cysteine residues at the C-terminal hypervariable regions in human HRAS and NRAS, which is necessary for RAS signaling, is catalyzed by the acyltransferase DHHC9 in complex with its accessory protein GCP16."]. The same paper shows GCP16 stabilising the enzyme without entering catalysis, which is what makes the
`GO:0002178` palmitoyltransferase-complex rows and the complex-level `GO:0043849` activity rows right.

## The pyroptosis rows, and a source defect

The GSDMD work is solid in human cells — knockdown or knockout of ZDHHC9 reduces GSDMD palmitoylation and pyroptosis,
and losing both ZDHHC5 and ZDHHC9 abolishes them [PMID:38530158; PMID:38599239] — but the **mouse arm of PMID:38530158
is negative**: "Zdhhc5 siRNA, but not Zdhhc9 siRNA, significantly suppressed pyroptosis in mBMDMs", which the authors
attribute to "ZDHHC9 protein expression was barely detectable in mBMDMs, potentially explaining why ZDHHC9 knockdown
showed no effect". So:

- the three pyroptosis rows (`GO:0140639` x3, `GO:0141201`) are **KEEP_AS_NON_CORE**, not ACCEPT — the enzyme does this,
  but it is not demonstrated in mouse macrophages;
- row 41 carries **IMP** from that paper against the mouse gene, which overstates what the mouse experiment showed. A
  `WRONG_EVIDENCE_CODE` / CHECK source defect is filed to UniProt suggesting ISS/ISO, confidence PROBABLE (the full text
  was read, so the negative result is not in doubt; whether the curator also used unpublished mouse data is).

## Untraceable MGI transfers

Six ISO rows have no matching donor row on human ZDHHC9 in the GOA release behind this review (checked in QuickGO,
2026-12-23) and are left **UNDECIDED** with a `propagation_review`: `GO:0005829` cytosol (also implausible for a
four-pass membrane protein), `GO:0006511` ubiquitin-dependent catabolism, `GO:0036503` ERAD, `GO:0051604` protein
maturation, `GO:0002826` negative regulation of Th1 response, `GO:0019062` virion attachment. The two
`GO:0044794` host-mediated-viral-process rows are also UNDECIDED, but for a different reason: their donor is a human IDA
from PMID:34599882, which is not in the publication cache and could not be read.

cGAS rows (`GO:0140896`, `GO:0141111` x2) are kept as non-core: the claim rests on UniProt's by-similarity FUNCTION text,
and the cached PMID:37802025 is about LYPLAL1-mediated cGAS *de*palmitoylation and does not name ZDHHC9.

`GO:0043687` post-translational protein modification was kept as non-core rather than TOO_GENERAL: GO's co-/post-
translational split means `GO:0018230` is not formally below it, so the entailment the enum wants does not hold in the
graph (validation warns if TOO_GENERAL is used here).
