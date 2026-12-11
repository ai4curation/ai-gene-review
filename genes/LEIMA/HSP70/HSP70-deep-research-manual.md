# Manual literature and family synthesis for L. major HSP70

Automated Perplexity deep research was unavailable for `LEIMA HSP70`, so this file records the manual synthesis used for the review.

## Identity and primary literature

UniProtKB:P14834 is a fragmentary 516-amino-acid Swiss-Prot representative for an L. major HSP70 locus. UniProt links the reviewed fragment to TriTrypDB LmjF.28.2780, records InterPro hits for an Hsp70 ATPase nucleotide-binding domain, the Hsp70 peptide-binding superfamily, and the Hsp70 family, and places the entry in PANTHER PTHR19375.

PMID:3186441 is the UniProt-cited sequence paper for P14834. The cached abstract reports the characterization of L. major genes encoding 70-kDa heat-shock proteins, four tandem hsp70 genes whose expression increases after a 25-to-37-C temperature shift, a separate fifth identical hsp70 gene whose high transcription is temperature independent, and mini-exon trans-splicing of hsp70 mRNAs. The abstract does not resolve the modern Friedlin copy corresponding to P14834/LmjF.28.2780.

PMID:17054823 is a later comparative study of HSP70 locus organization and expression across Leishmania species. The abstract reports HSP70-I and HSP70-II loci and notes a discrepancy between the authors' L. major copy-number data and the genome database. It does not directly assay the P14834 product.

## PTHR19375 and missing IBA

The seeded P14834 GOA snapshot contains only InterPro2GO ATP-binding and ATP-hydrolysis IEA rows. It has no GO-Central IBA rows from PTHR19375. The sibling L. donovani review at `genes/LEIDO/HSP70` describes the same absence for full-length P17804, so the review records the missing HSP70-family IBA rows as a PAINT/GOA export-scope or near-zero-IBA taxon query rather than a P14834-specific fragment-scoping explanation.

The cached PTHR19375 PAINT slice includes ancestral positive IBD rows at `PTN000452648` for `GO:0016887` ATP hydrolysis activity, `GO:0031072` heat shock protein binding, `GO:0042026` protein refolding, and `GO:0044183` protein folding chaperone. The review adds the ATP-dependent chaperone child `GO:0140662` because PTHR19375's family-root Hsp70 chaperone placement is sound for an Hsp70-family LmjF.28.2780 product, the accepted rows already support ATP binding and hydrolysis, and the chaperone row is absent from the seeded snapshot. The `GO:0044183` seeds bracket `PTN000452648`, while the `GO:0031072` and `GO:0042026` seeds all fall under PTN002321897 rather than spanning both root branches, so those sibling rows are left as lower-priority PAINT leads pending L. major HSP70-specific evidence.

No cytoplasm row is added. P14834 has no UniProt subcellular-location comment and no seeded cellular-component row. The HSP70 fragment has the expected Hsp70 family architecture but no direct LmjF.28.2780 localization assay in the cached abstracts.

## Existing annotations

- `GO:0005524` ATP binding: accept. UniProt records the Hsp70 ATPase_NBD and Hsp70-family InterPro signatures on the P14834 fragment.
- `GO:0016887` ATP hydrolysis activity: accept. P14834 is an Hsp70-family protein with the ATPase_NBD InterPro hit, and PTHR19375 places ATP hydrolysis at the ancestral Hsp70/DnaK node.
- `GO:0140662` ATP-dependent protein folding chaperone: add by curator inference from the PTHR19375 protein-folding-chaperone PAINT root node and the accepted Hsp70 ATP-binding/ATP-hydrolysis rows.
