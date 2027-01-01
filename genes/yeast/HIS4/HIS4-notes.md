# HIS4 (YCL030C, P00815) notes

Pathway context: YeastPathways HISTSYN-PWY, steps 2 (EC 3.6.1.31), 3 (EC 3.5.4.19) and the final histidinol dehydrogenase step (EC 1.1.1.23).

- Trifunctional single polypeptide: [source: PMID:379004 "These three activities co-purify with a single protein which has a subunit molecular weight of 95,000"]; [source: PMID:379004 "All this evidence shows that the product of the his4 region is a trifunctional, 95,000-dalton protein."]; native homodimer (preliminary) per same abstract.
- Genetic cluster: "A cluster of genes controlling three enzymes in histidine biosynthesis in Saccharomyces cerevisiae." (PMID:5919326) (abstract unavailable).
- HisD domain binds Zn2+ and uses 2 NAD+ [source: file:yeast/HIS4/HIS4-uniprot.txt "Note=Binds 1 zinc ion."]; zinc proteome survey [PMID:30358795].
- Induction by amino acid and purine starvation via GCN4 [UniProt:P00815, citing PMID:8336737].
- Protein binding IPI rows (Fmp48, high-throughput MS: PMID:11805837, PMID:20489023) are uninformative; REMOVEd per repo policy (no more specific MF supported).
- Generic oxidoreductase (GO:0016616) -> MODIFY to GO:0004399. Superpathway nucleotide biosynthesis RCA REMOVEd.
- Family note: fungal/plant-style fusion; in bacteria HisI, HisE, HisD are separate or HisIE fused.
