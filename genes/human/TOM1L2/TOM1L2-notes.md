# TOM1L2 manual notes

Manual review, 2026-12-08.

Deep-research generation through the Falcon/Perplexity stack was unavailable in this checkout, so the primary curation notes are recorded here from the cached publications.

## Core evidence

- PMID:16412388 is the main TOM1L2 primary paper in the cached set. It shows that TOM1L2 GAT binds Tollip, that TOM1L2's C-terminal region is part of the set of TOM1-family C termini that interact with clathrin, and that coexpressed Tollip recruits TOM1-family proteins with clathrin to endosomes.
- PMID:16479011 states only that overexpressed TOM1 and TOM1L2 associate with Src and affect mitogenic signaling. This was treated as weak, overexpression-based evidence for TOM1L2 signaling rows rather than a core signaling function.
- PMID:23023224 reports TOM1L2 as a MYO6 interactor in the autophagy/endosome study, but the paper's mechanistic model follows TOM1 rather than demonstrating the same autophagosome-maturation role for endogenous TOM1L2.

## Curation decisions

- Clathrin binding is the only TOM1L2 molecular function kept as core; the endosome row was retained because the Tollip coexpression abstract states endosomal recruitment, but the stronger TOM1 ubiquitin/PI5P/PtdIns(3)P/autophagy functions were not projected to TOM1L2.
- The InterPro phosphatidylinositol-binding transfer was left undecided because TOM1L2 shares the VHS/GAT signatures behind the mapping but the cached literature does not directly show TOM1L2 phosphoinositide binding or a TOM1-to-TOM1L2 residue comparison; the ubiquitin-binding rows were likewise left undecided where this pass found no TOM1L2-specific assay.
- The `GO:0007165` IBA and direct TOM1L2 experimental mitogenic row were retained as non-core because the cached PMID:16479011 abstract reports only overexpressed TOM1L2/Src signaling, not a core endosomal-adaptor function.
- Broad high-throughput `GO:0005515` rows and exosome proteomics rows were pruned or left undecided according to whether the cached paper exposed TOM1L2-specific evidence.
