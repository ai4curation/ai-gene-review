# CYTLG notes

`just deep-research-openai IXOSC CYTLG --fallback perplexity-lite` was attempted
on 2026-12-09, but the OpenAI provider was unavailable locally and the
perplexity-lite fallback was also unavailable through `deep-research-client`.
Manual review used the cached Sialostatin-L primary papers, the reviewed
UniProtKB record, the PTHR46186 PAINT extract, and the CYTLG-specific PANTHER
19.0 phylogenetic extract.

CYTLG/B7PKZ2 is the Wikel-reference genomic accession for a 133 aa secreted
salivary cystatin-L, while Q8MVB6 is the PE 1 mRNA-derived Sialostatin-L
accession already reviewed in `genes/IXOSC/Sialostatin-L`. The two UniProt
records map to the same VectorBase ISCI018603/ISCW018603 loci, but GOA split
the evidence: the B7PKZ2 genomic entry received the two experimental rows from
the original Sialostatin-L papers, while Q8MVB6 carries only four electronic
rows. This review therefore treats B7PKZ2 as the genomic counterpart of Q8MVB6
and keeps the experimental rows on their attached accession while recording a
question about whether UniProtKB should merge or otherwise reconcile the
duplicate entries.

UniProt maps B7PKZ2 to the ISCW018603 locus, places it in PTHR46186:SF2,
predicts a signal peptide at residues 1-19 and a mature cystatin chain at
residues 20-133, and curates the extracellular row by similarity to Q8MVB6
Sialostatin-L.

The core activity is kept as `GO:0004869` cysteine-type endopeptidase inhibitor
activity. The PTHR46186 PAINT root node PTN005285938 is seeded by B7PKZ2 itself
for this activity and by its close I. scapularis paralog B7PKZ1, and the 2010
full-text structural paper confirms that Sialostatin-L directly inhibits
papain, cathepsin L and cathepsin S.

The extracellular-region rows are kept because the mature protein is a secreted
salivary cystatin. The 2006 Sialostatin-L paper verified cystatin activity in
I. scapularis saliva, the ISS from Q8MVB6 is a redundant same-gene transfer
rather than independent ortholog evidence, and the PTHR46186
extracellular-region IBD is also seeded by B7PKZ2.

PMID:19494265 supplies the direct host-adaptive immune mechanism: Sialostatin-L
binds host cathepsin S in dendritic cells, impairs invariant-chain processing
and MHC class II peptide loading, and thereby suppresses antigen-specific CD4+
T-cell proliferation. The core function mirrors the existing Q8MVB6
Sialostatin-L review by naming both `GO:0052170` symbiont-mediated suppression
of host innate immune response and `GO:0039504` symbiont-mediated suppression
of host adaptive immune response as host-directed processes.

The cytoplasm and vesicle rows are marked as over-annotated. Both PAINT rows sit
at the PTHR46186 Eumetazoa family root. That placement over-propagates generic
type-2-cystatin cytoplasm/vesicle components to the B7PKZ2 salivary effector;
for vesicle specifically, the two seeds sit in a rat duplication clade 12 steps
below the node and outside CYTLG's branch.
