# MRPL41 evidence by assay

## Ribosome identity

IPR019189 identifies mitochondrial ribosomal protein L41 in Q8IXM3. The signature specifies the mitochondrial large-subunit family. Yeast YmL27 is the ortholog of human mL41, whereas human bL27m belongs to a separate family. [Source](https://www.uniprot.org/uniprotkb/Q8IXM3/entry)

All 124 modeled residues of human mL41 chain 9 in 7QI4 match mature Q8IXM3, from Gly14 through Arg137. Its interface with mitochondrial 16S rRNA contains 61 distinct residue–nucleotide pairs within 4 Å. Lys24 NZ lies 2.58 Å from the OP2 phosphate oxygen of U2422, and Arg49 NH1 lies 2.57 Å from C2415 O2. [Source](https://www.rcsb.org/structure/7QI4)

MRPL24 patient fibroblasts had reduced MRPL41 signal in large-subunit gradient fractions in Figure 5 of PMID:32344152. This experiment measures mL41 as a constituent of the affected 39S particle. [Source](https://pubmed.ncbi.nlm.nih.gov/32344152/)

## Interaction evidence

Primary HeLa Table S1 row 754 identifies mL41 (NP_115866) in the crosslinked sample and excludes it from the control. “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/). [Matched row](MRPL41-bioinformatics/rna_capture.tsv)

The primary embryonic kidney cell-line Table S1 row 236 identifies Q8IXM3 in class I. Its mean log2 fold change was 4.08. “Application to a human embryonic kidney cell line identified close to 800 proteins.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/). [Matched row](MRPL41-bioinformatics/rna_capture.tsv)

Witt et al. detected human MRPL41 and TRIM63 (MuRF1, Q969Q1) by two-hybrid assay in EBI-7746557 and by pull-down in EBI-7745436. These are records for the original PMID:18157088 partner. [Source](https://www.ebi.ac.uk/intact/interaction/EBI-7745436)

HuRI records human TMED8 (Q6PL24) and MRPL41 in validated two-hybrid experiment EBI-24805989. The array and pooled records cite the same paper and identify the same two accessions. [Source](https://www.ebi.ac.uk/intact/interaction/EBI-24805989)

## Interpretation of the growth studies

Yoo et al. localized human MRPL41 to mitochondria and examined its effects on p53, p27 and cell growth. Independent human large-subunit and 55S structures resolve the protein in the mitoribosome. The cell-growth experiments do not themselves measure mitochondrial peptide synthesis. [Source](https://pubmed.ncbi.nlm.nih.gov/16024796/)

Human studies report p53 stabilization and apoptosis under growth-inhibitory conditions, and p53-independent G1 arrest associated with p27. Depletion of MRPL41 also released cultured cells from serum-starvation-induced G1 arrest. These cell-state effects are distinct from the structural activity of the mature mitoribosomal protein. [Source](https://pubmed.ncbi.nlm.nih.gov/16256947/)

BMRP is an alias of MRPL41 in the BCL2 interaction studies. Physical association was detected independently of the ribosome structures. BCL2-sensitive cell death was studied in cell culture, and the binding and cell-death readouts are separable. [Source](https://pubmed.ncbi.nlm.nih.gov/22711503/)

Figure 5d measures mL41 in sucrose-gradient fractions from fibroblasts carrying MRPL24 p.Leu91Pro. Fractions 6–8, corresponding to the large subunit, have lower mL41 signal than controls. In three human wild-type models, mL41 and uL24m make 44 residue-pair contacts within 4 Å in each model. The closest heavy-atom distance from uL24m Leu91 to mL41 is 31.57 Å in 7QI4, 30.95 Å in 6ZM5 and 30.38 Å in 5OOM. The phenotype supports impaired large-subunit assembly; these coordinates place Leu91 away from the direct mL41 contact surface. [Di Nottia et al., Figure 5](https://arpi.unipi.it/retrieve/e0d6c92e-c09b-fcf8-e053-d805fe0aa794/Marchese%202020.pdf#page=7) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5) · [5OOM](https://www.rcsb.org/structure/5OOM)

In the same yeast large-subunit reconstruction, author chain 3 is mL41 (P36526, historically YmL27) and author chain R is bL27m (P12687). The distinct sequences and entity assignments resolve the naming ambiguity in the yeast evidence. [PDBe chain mappings for 3J6B](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/3j6b)

## Matrix and RNA assignments

MitoCarta assigns Q8IXM3 to the matrix, including matrix-directed APEX evidence. The MitoCoP extraction category for this accession is ambiguous. Protein group 7938 lists MRPL27 as a historical alias of MRPL41. Q9P0M9 is a separate protein. [Accession-specific workbook rows](MRPL41-bioinformatics/inventories.tsv)

In human 7QI4, 61 mL41–16S rRNA residue pairs fall within 4 Å. The closest modelled mRNA atom is 101.49 Å away. The corresponding mRNA distances in 6ZM5 and 6ZSA are 102.19 and 102.91 Å. The RNA capture assays do not resolve the partner. “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/). [Coordinate measurements](MRPL41-bioinformatics/structure.tsv)
