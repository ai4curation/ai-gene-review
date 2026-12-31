# MGME1 family evidence

PANTHER 19.0 places 34 sequences from 31 species in this family. SF5 contains the three invertebrate representatives. SF3 contains the characterized mammalian proteins, Monosiga A9V0I0 and the archaeon A9A291. The two mitochondrial gains exclude the archaeal leaf. The alignment preserves acidic residues at the positions of human Asp238 and Asp251 and lysine at Lys253. [Tree and residue counts](family.tsv) · [PAINT gains](PTHR31340-paint.tsv)

Human assays establish that conservation of the active site is informative about nuclease chemistry, while cleavage preference depends on the substrate. [PMID:23358826](https://pubmed.ncbi.nlm.nih.gov/23358826/) “Ddk1 lacks detectable ribonuclease activity and degrades DNA mainly in a 3′–5′ direction with a strong preference for single-stranded DNA.” [PMID:35934053](https://pubmed.ncbi.nlm.nih.gov/35934053/) “Our results show that MGME1 localizes to a 5′-end under equilibrium binding conditions and prefers to cleave ssDNA in a 5′–3′ direction.”

Mouse loss-of-function genetics independently establish a replication phenotype in mammals. [PMID:29572490](https://pubmed.ncbi.nlm.nih.gov/29572490/) “The Mgme1−/− mice are viable but exhibit an mtDNA replication stalling phenotype that surprisingly shows a tissue-specific pattern and is associated with decreased mtDNA copy number and an accumulation of mtDNA deletions.”

Regenerate the tree and alignment table from the repository root with python interpro/panther/PTHR31340/family.py. The input is the PANTHER 19.0 release database at .cache/panther_release/PANTHER19.0.sqlite. Alignment columns and human residue numbers are one-based. Subfamily counts include all aligned leaves, including gaps.
