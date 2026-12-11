# TOM1L1 manual notes

Manual review, 2026-12-08.

Deep-research generation through the Falcon/Perplexity stack was unavailable in this checkout, so the primary curation notes are recorded here from the cached publications.

## Core evidence

- PMID:15611048 identifies TOM1L1 as an adaptor for multivesicular-body sorting machinery: its VHS domain binds HRS, its PTAP motif binds TSG101, Myc-TOM1L1 is cytosolic and recruited to endosomes by HRS, and its C-terminal tyrosine motifs bind Src-family kinases plus GRB2 and PIK3R1.
- PMID:16412388 shows TOM1L1 and TOM1L2 GAT-domain interaction with Tollip and clathrin interaction by the C-terminal regions of all TOM1-family proteins; coexpressed Tollip recruits all three family members with clathrin onto endosomes.
- PMID:16479011 identifies TOM1L1 as a Src-family kinase substrate/activator and shows negative regulation of PDGF-induced Src mitogenic signaling through modulation of SFK-receptor association.
- PMID:19798056 shows EGF-stimulated TOM1L1 phosphorylation by Src-family kinases, transient TOM1L1 interaction with activated EGFR through GRB2/SHC, recruitment from cytosol to plasma membrane and early endosome, and TOM1L1-dependent EGFR endocytosis via the C-terminal clathrin-heavy-chain interaction motif.

## Curation decisions

- TOM1L1's core direct function was represented as a phosphorylated EGFR endocytic adaptor that binds clathrin heavy chain. The Src/PDGF signaling and HRS/TSG101 MVB-sorting roles were retained as non-core or contextual rather than expanded into broad new process rows.
- The InterPro phosphatidylinositol-binding row was left undecided: TOM1L1 shares the VHS/GAT signatures behind the mapping and its GAT domain binds ubiquitin/Tollip, but the cached literature did not expose a TOM1L1-specific phosphoinositide-binding assay or a residue-loss comparison to TOM1.
- The negated `GO:2000278` row was accepted because the cited PMID:16479011 abstract specifically says TOM1L1 does not affect DNA synthesis induced by constitutively active SrcY527F, even though it inhibits PDGF-induced DNA synthesis.
- The 1999 TOM1 homology paper does not directly localize TOM1L1 to lysosomes; the old lysosome TAS row was therefore marked over-annotated.
- Broad high-throughput `GO:0005515` rows from yeast-two-hybrid, BioPlex, OpenCell, and related screens were removed as uninformative protein-binding assertions.
