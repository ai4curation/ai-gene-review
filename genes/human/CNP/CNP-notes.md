# CNP review notes

## Family and PAINT

CNP is the only reviewed human member of PANTHER:PTHR10156. The local PAINT
file has two root IBD rows at PTN000016488: `GO:0004113` 2',3'-cyclic-nucleotide
3'-phosphodiesterase activity and `GO:0005737` cytoplasm. The enzyme activity is
sound across the singleton family. The cytoplasm IBD is broad but not a clean
pruning case: the human row itself rests on the wrong BHF-UCL cytoplasm seed,
but the other vertebrate seeds and the human cytoskeletal literature still put
CNPase in intracellular, cytoplasm-side contexts.

## Wrong CNP expansion in PMID:12379507

PMID:12379507 uses CNP to mean C-type natriuretic peptide, the secreted NPPC
gene product, not CNPase: "Three of these vasoactive factors are adrenomedullin,
C-type natriuretic peptide (CNP) and endothelin-1 (ET-1)". The extracellular
region and cytoplasm rows assigned by BHF-UCL are therefore on the wrong human
gene and should be repointed from UniProtKB:P09543/CNPase to
UniProtKB:P23582/NPPC.

## Melanosome and module checks

The current UniProt CC:SUBCELLULAR LOCATION block has no CNPase melanosome
statement, and the reviewed CNP papers did not identify a CNP-specific
melanosome assay. The UniProt GOA row still carries a melanosome IEA from
UniProtKB-SubCell:SL-0161, but current curated text only supports myelin/cell
membrane, cell cortex and mitochondrial pools.

No production GO-CAM in `gocams/index.tsv` contains UniProtKB:P09543, and
PTHR10156 has only one reviewed human member. CNP has isoform-specific
locations, but there is no multi-protein biological module to review in this
family PR.
