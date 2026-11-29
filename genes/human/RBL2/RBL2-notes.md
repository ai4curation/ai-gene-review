# RBL2 notes

RBL2 encodes p130, the pocket-protein subunit of the human quiescent DREAM
complex. Litovchick et al. identified a p130/E2F4 complex containing mammalian
MuvB components and reported that "DREAM bound to more than 800 human promoters
in G0 and was required for repression of E2F target genes" [PMID:17531812]. This
is the strongest direct support for chromatin localization,
promoter-specific chromatin binding, transcriptional repression and negative
regulation of G1/S entry by RBL2.

RBL2/p130 and RBL1/p107 were both detected at the NANOS1 promoter: "ChIP
experiments using antibodies targeting the dREAM complex components, E2F4, p107,
and p130, confirmed that all three proteins bind directly to the promoter of
NANOS1 (NOS1) in human fibroblasts" [PMID:25100735]. That result supports
promoter-specific chromatin binding by the RBL2-containing complex, while the
sequence-specific DNA contacts are supplied by E2F/DP and LIN54 rather than p130
itself.

DGKzeta binds p107 and p130 and pRB/p107/p130 stimulate DGKzeta activity in vitro
[PMID:16286473], so the GO:0043550 regulation-of-lipid-kinase row was refined to
GO:0090218 positive regulation of lipid kinase activity. This is retained as a
secondary regulatory branch rather than as the central DREAM/E2F function.

The current Human Protein Atlas RBL2 subcellular page reports "Localized to the
Nucleoplasm (supported), Nucleoli rim (supported), Mitotic chromosome (approved)"
with antibody HPA019703 on 2026-11-29. The nucleoplasm row matches p130's
promoter-chromatin function; the nucleolus row is kept as non-core because the
GOA row comes directly from the HPA screen and the localization is not the main
site of RBL2 action.

Bare GO:0005515 protein-binding rows were removed uniformly, including viral,
phosphatase, PML/TBX2, LIN54 and E4F1 interactions, because the term itself is
the generic protein-binding root. The PMID:10869426 visible abstract explicitly
distinguishes pRB from p107/p130 for p120E4F binding, but no wrong-gene source
defect is needed for a GO:0005515 row that is already removed by policy.
