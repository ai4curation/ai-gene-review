# FAAH2 in human cells

**Substrate specificity.** Wei and colleagues compared the two human enzymes directly. Both hydrolyzed the primary amide oleamide efficiently. FAAH1 had higher activity against anandamide in the cell-free assay. Kaczocha and colleagues compared the same enzymes in homogenates and intact cells. For anandamide and palmitoylethanolamide, the FAAH2 rates in intact cells were about 30–40% of the FAAH1 rates. These measurements support cellular N-acylethanolamine turnover in addition to primary amide hydrolysis. Anandamide is an ethanolamide of arachidonate (20:4); the monounsaturated substrates in the comparison include oleamide and oleoylethanolamide (18:1). [Wei et al.](https://pubmed.ncbi.nlm.nih.gov/17015445/) · [Kaczocha et al.](https://pubmed.ncbi.nlm.nih.gov/19926788/)

**Localization and pathway.** In Figure 3F of Kaczocha et al., tagged human FAAH2 cofractionated with the lipid-droplet protein ADRP and was excluded from the calnexin-positive ER fractions. The microscopy and protease-protection experiments support a cytoplasm-facing enzyme at the droplet surface. The lipid droplet has a phospholipid monolayer. Hydrophobic sequence or recovery in a membrane pellet alone cannot distinguish that location from insertion into a bilayer. Reactome places FAAH2 hydrolysis of anandamide under arachidonate metabolism because cleavage releases arachidonate. [Kaczocha et al., Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2807334/) · [Reactome reaction](https://reactome.org/content/detail/R-HSA-5693751)

**Endogenous substrate.** Sirrs and colleagues found reduced AEA hydrolysis and elevated endogenous AEA in fibroblasts carrying the p.Ala458Ser variant. The authors detected FAAH2 in the fibroblasts and did not detect FAAH1. This supports a role for FAAH2 in anandamide turnover in human cells. The comparison involved one affected individual; it does not establish a specific neurological function. [Sirrs et al., Figure 2 and Supplementary Figure S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4423390/)

## PANTHER family PTHR43372

Release 19.0 contains 53 leaves in four subfamilies. The reviewed InterPro entries are the human Q6GMR7 and zebrafish Q6DH69 and Q05AM4, all in SF4. McPartland and colleagues identified the two fish paralogs by combining genomic, expression, phylogenetic and synteny evidence. This study did not measure turnover of oleamide or anandamide by the fish proteins. The human expression and activity studies distinguish FAAH2 from FAAH1. [Zebrafish study](https://pubmed.ncbi.nlm.nih.gov/17256142/) · [Human enzyme comparison](https://pubmed.ncbi.nlm.nih.gov/17015445/)

I mapped UniProt Q6GMR7 Lys131, Ser206 and Ser230 to alignment columns 122, 197 and 221 (one-based) using the release tree's full sequences and FamilyAlignment.embedding. All three positions map unambiguously in the human sequence. UniProt assigns their catalytic roles by similarity. The alignment tests conservation of the amidase machinery; it cannot determine the preferred lipid substrate.

- SF1 includes Drosophila CG5112 (Q9VBQ5), an Anopheles protein and a Tribolium protein. All three retain KSS.
- SF2 includes Drosophila CG5191 (Q9I7I6), an Anopheles protein and a Tribolium protein. All three retain KSS.
- SF3 contains five insect proteins, including Drosophila CG7900 (Q9VHV9) and Q9VHW0. All five retain KSS.
- In SF4, 37 of 42 leaves retain KSS, including human FAAH2 and both zebrafish paralogs. The lancelet entry A0A9J7HVY5 has isoleucine in the Ser230 column. Four other rows have alignment gaps at one or more positions. A gap alone does not establish loss of the corresponding residue from the full protein.

The release 19.0 tree has 102 persistent node IDs. None has a node-level annotation in the 2026-08-28 PAINT IBD file. The human GOA table contains no IBA row.

The Falcon and Perplexity research providers were unavailable. These notes draw on the primary studies and the release 19.0 alignment.

### Evidence checked against the primary studies

Wei et al. Figure 4B and Table 2 identify oleoylethanolamide (18:1) as the favored N-acylethanolamine in the human FAAH2 panel. Anandamide is the 20:4 comparator. The same study measured breakdown of the primary amide oleamide, a substrate for the existing GO term “fatty acid primary amide catabolic process” (GO:0062127). [Wei et al., Figure 4 and Table 2](https://doi.org/10.1074/jbc.M606646200) · [GO:0062127](https://www.ebi.ac.uk/QuickGO/term/GO:0062127)

QuickGO returned no annotations to GO:0062127 across all taxa, using both exact and descendant searches. The same search returned annotations for its parent GO:0062126 and IDA annotations to GO:0070291 on the plant N-acylethanolamine hydrolases G7ISB0 and Q0JFH7. GO:0062127 therefore supplies process context for the measured oleamide reaction in the core summary. The gene review proposes a new GOA row only for GO:0070291, for which same-role comparators could be verified.

The family alignment table records one row per PANTHER 19.0 leaf. For each leaf, its subfamily, species, accession and persistent node come from the release tree. The three letters are the match states in columns 122, 197 and 221 of the released PTHR43372 alignment. A hyphen denotes a gap at that column. The human sequence aligns unambiguously to Lys131, Ser206 and Ser230 in UniProt sequence version 1. The lancelet entry has KSI. The four gapped rows retain the nucleophile and have incomplete charge-relay coverage. [PANTHER 19.0 source archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PTHR43372 alignment extract](../../../interpro/panther/PTHR43372/PTHR43372-catalytic-site.tsv)
