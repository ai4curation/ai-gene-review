# RBL1 notes

RBL1 encodes p107, one of the three human pocket proteins with RB1 and RBL2/p130.
Like p130, p107 can assemble with E2F-DP and MuvB components in DREAM/LINC-family
repressor complexes, although p130 is the canonical quiescent DREAM subunit. The
DREAM review summarizes this shared pocket-protein state: "p130 or p107 forms a
multi-subunit protein complex containing dimerization partner (DP), RB-like, E2F
and MuvB (DREAM) that represses most if not all cell cycle gene expression during
quiescence" [PMID:23842645].

The direct promoter-binding row is supported by the NANOS1 promoter study:
"experiments using antibodies targeting the dREAM complex components, E2F4,
p107, and p130, confirmed that all three proteins bind directly to the promoter of
NANOS1 (NOS1) in human fibroblasts" [PMID:25100735]. This supports
promoter-specific chromatin binding through a p107-containing complex, not
sequence-specific DNA binding by p107 itself.

p107 and p130 have a non-core lipid-kinase regulatory branch. DGKzeta bound both
pocket proteins and pRB/p107/p130 stimulated DGKzeta activity in vitro
[PMID:16286473], so the GO:0043550 regulation-of-lipid-kinase row was refined to
GO:0090218 positive regulation of lipid kinase activity.

The CAFA nucleoplasm row points to PMID:8245034. The cached paper is abstract-only
and describes purified HPV16 E7 binding retinoblastoma protein and dissociating
E2F in vitro; the visible title and abstract do not mention RBL1/p107 or a
nucleoplasmic localization assay. The RBL1 nucleoplasm term is retained on the
strength of the current Human Protein Atlas RBL1 page, which reported enhanced
nucleoplasm localization with antibodies HPA054962 and HPA056525 when inspected
on 2026-11-29, but the CAFA source reference should be checked.

Bare GO:0005515 protein-binding rows were removed unless the row's evidence
supported a more informative binding activity: E2F4/DP1 rows are refined to
RNA polymerase II-specific DNA-binding transcription factor binding and PP2A
B55alpha rows, including the PMID:38123684 p107/B55 NMR row, are refined to
protein phosphatase 2A binding. The remaining interaction
partners are informative in GOA WITH/FROM and often biologically real, but
GO:0005515 itself is the generic protein-binding root covered by the
protein-binding policy.
