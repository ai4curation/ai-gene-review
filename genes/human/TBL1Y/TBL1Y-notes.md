## 2026-12-05 manual review notes

Perplexity deep research was unavailable (`Provider 'perplexity' not available`), so this review uses the cached GOA primary papers and UniProt record directly.

TBL1Y is a Y-linked TBL1X paralog in the same PTHR22846 family. It inherits the conserved NCOR/SMRT/HDAC3 corepressor-complex rows from the PANTHER PTN000521099 node that is directly grounded by TBL1X and TBL1XR1 evidence. UniProt describes the same inferred nuclear-receptor corepressor/cofactor-exchange role for TBL1Y by similarity to TBL1X/TBL1XR1.

The direct human TBL1Y paper is a hereditary-hearing-loss case study: it found a Y-linked family carrying a TBL1Y p.Asp69Val variant, showed restricted expression in adult human cochlea and prostate, and described reduced stability/misfolding for the variant protein [PMID:30341416]. That paper supports the direct nucleus row and an NCOR2 interaction but does not add a specific GO molecular function beyond the inherited corepressor function; the NCOR2 IPI row remains a bare `protein binding` removal.

The HPA `nucleoplasm` row is plausible for a transcriptional coregulator. A 2026-12-06 Human Protein Atlas TSV search for TBL1Y returned the ENSG00000092377/TBL1Y row with `Reliability (IF): Supported`, `Subcellular location: Nucleoplasm`, `Subcellular main location: Nucleoplasm`, and antibody HPA050857, so the GO_REF:0000052 row is accepted from the exact HPA claim.
