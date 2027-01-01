## 2026-12-12 codex review

Reviewed the HEY branch of PTHR10985 after fetch-gene, UniProt/GOA seeding, PAINT lineage extraction, and cached primary-paper review.

- HEY proteins are nuclear bHLH repressors and Notch effectors; PMID:10964718 and PMID:11095750 support the Notch-response claim across the HEY clade.
- The PAINT GO:0050767 neurogenesis assertion is over-deep for HEY1/HEY2/HEYL: the PTHR10985 seed MRCA sits in a different branch below PTN000105428, so the IBA rows are marked over-propagated rather than used as core developmental functions.
- Many narrow cardiac and renal process transfers were left UNDECIDED because the cached sources do not expose row-specific evidence for direct participation by the human proteins.
- PMID:26068074 supports HEY1-dependent relocalization of overexpressed FBXO45/SKP1/PAM ubiquitin-ligase components, but the paper reports that FBXO45 does not alter HEY1 transcriptional repression, so that candidate mechanism is noted without promoting it to core HEY1 biology.

## 2026-12-12 review follow-up

- The HEY1 UniProt FUNCTION statement specifically says HEY1 is "required for the Notch-induced endocardial epithelial to mesenchymal transition", so the broad valve, broad septum and endocardial-EMT rows supported by that statement are retained as non-core developmental biology; named aortic-, pulmonary-, atrioventricular- and ventricular-valve or septum subclasses are left UNDECIDED when the cached evidence does not resolve the specific structure.
- The remaining narrow GO_REF:0000024 mouse Hey1 developmental transfers are manual curator ortholog transfers that still need source-side review, not Ensembl Compara projections.
- HEY1 dimerization is a core molecular function supported by the UniProt self-association statement and the IntAct HEY1-HEY2 reciprocal interaction line; the unrelated FBXO45/SKP1/PAM relocalization model is not promoted to core HEY1 biology.
- The PMID:11866539 cache is abstract-only and reports endothelial tube-formation expression profiling, identifying "Id2 (an inhibitory bHLH transcription factor)" rather than HEY1; the angiogenesis IEP row is therefore left UNDECIDED rather than called a HEY1 angiogenesis assay.
- The PMID:26786210 cache is abstract-only and describes a cardiac-conduction-system review with "regulatory mechanisms and transcriptional networks underlying CCS formation and function"; because the abstract does not name HEY1, the HEY1 NAS conduction-system row remains UNDECIDED.
