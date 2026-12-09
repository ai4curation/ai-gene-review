# KANK2 notes

Deep research via Falcon with the Perplexity Lite fallback was attempted on 2026-12-09, but
the local research runner exposed only the `claude_code` provider. This review was therefore
assembled manually from the cached UniProt record, GOA stubs, cached primary papers, and the
PTHR24168 PAINT slice.

KANK2/SIP diverges from KANK1 toward soluble sequestration roles. The SRC paper
[PMID:17476305, "Both gain-of-function and loss-of-function experiments indicate that SIP
functions to sequester SRC coactivators in the cytoplasm and buffer the availability of these
coactivators"] supports negative regulation of nuclear-receptor transcription through
cytoplasmic SRC retention. The vitamin-D paper [PMID:24671081, "KANK2 encodes the steroid
receptor coactivator (SRC)-interacting protein (SIP)"] extends this mechanism to VDR in
patient keratinocytes.

The AIFM1 paper [PMID:22371500, "steroid receptor coactivator-interacting protein (SIP)
interacts directly with AIF in mitochondria"] supports the mitochondrial programmed-cell-death
branch. The podocyte paper [PMID:25961457, "In rat glomeruli and cultured human podocytes,
KANK2 interacted with ARHGDIA"] supports the ARHGDIA/RHOA pathway and kidney/podocyte
phenotype rows.

The KANK2 GOA table also contains 212 bare `GO:0005515` IPI rows from targeted and
proteome-scale interaction screens. They were all left as distinct rows but removed under the
generic protein-binding policy; the meaningful partners with direct functional support are
handled by the process and component rows.

PMID:17476305 is abstract-only in the local cache. The abstract supports SRC retention and
transcriptional regulation, but not the exact G1/S-transition and cell-population-proliferation
rows, so those cell-cycle rows remain `UNDECIDED`.
