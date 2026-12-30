# KANK4 notes

Deep research via Falcon with the Perplexity Lite fallback was attempted on 2026-12-09, but
the local research runner exposed only the `claude_code` provider. This review was therefore
assembled manually from the cached UniProt record, GOA stubs, cached primary papers, and the
PTHR24168 PAINT slice.

KANK4 is lightly characterized. The KANK-family cloning paper [source: PMID:17996375 "Kank family genes showed variations in the expression level among tissues and kidney cell lines"] directly
introduced KANK4 and reported NIH3T3 overexpression evidence consistent with a shared role in
actin stress-fiber formation. The podocyte genetics paper [source: PMID:25961457 "In rats, KANK1, KANK2, and KANK4 all localized to podocytes in glomeruli"] supports a podocyte pool but does
not directly establish the KANK2 ARHGDIA/RHOA mechanism for KANK4.

The six BioPlex `GO:0005515` rows from PMID:32296183 were all removed as generic protein
binding. No KANK4-specific molecular activity beyond the inherited actin-polymerization
branch is currently supported well enough for a new term.
