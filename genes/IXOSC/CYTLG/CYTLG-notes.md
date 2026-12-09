# CYTLG notes

`just deep-research-openai IXOSC CYTLG --fallback perplexity-lite` was attempted
on 2026-12-09, but the OpenAI provider was unavailable locally and the
perplexity-lite fallback was also unavailable through `deep-research-client`.
Manual review used the cached Sialostatin-L primary papers, the reviewed
UniProtKB record, the PTHR46186 PAINT extract, and the CYTLG-specific PANTHER
19.0 phylogenetic extract.

CYTLG/B7PKZ2 is the Wikel-reference genomic accession for a 133 aa secreted
salivary cystatin-L. UniProt maps it to the ISCW018603 locus, places it in
PTHR46186:SF2, predicts a signal peptide at residues 1-19 and a mature
cystatin chain at residues 20-133, and curates the extracellular row by
similarity to Q8MVB6 Sialostatin-L.

The core activity is kept as `GO:0004869` cysteine-type endopeptidase inhibitor
activity. The PTHR46186 PAINT root node PTN005285938 is seeded by B7PKZ2 itself
for this activity and by its close I. scapularis paralog B7PKZ1, and the 2010
full-text structural paper confirms that Sialostatin-L directly inhibits
papain, cathepsin L and cathepsin S.

The extracellular-region rows are kept because the mature protein is a secreted
salivary cystatin. The 2006 Sialostatin-L paper verified cystatin activity in
I. scapularis saliva, and the PTHR46186 extracellular-region IBD is also seeded
by B7PKZ2.

The cytoplasm and vesicle rows are marked as over-annotated. Both PAINT rows sit
at the PTHR46186 Eumetazoa family root. That placement over-propagates generic
type-2-cystatin cytoplasm/vesicle components to the B7PKZ2 salivary effector;
for vesicle specifically, the two seeds sit in a rat duplication clade 12 steps
below the node and outside CYTLG's branch.
