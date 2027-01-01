# KT2440 ZnuA and ZnuB comparisons

Wu et al. assign PP_0120 and PP_0117 to ZnuA and ZnuB in Table 3, respectively. To test those assignments against the experimentally studied E. coli K-12 proteins, we aligned each complete KT2440 sequence to its named E. coli counterpart in PANTHER 19.0. The global alignments used BLOSUM62 with gap opening and extension scores of −10 and −0.5. Identity counts exclude gap columns. [KT2440 locus assignments](https://academic.oup.com/femsre/article/35/2/299/660586)

PP_0120 and E. coli ZnuA (P39172) share 121 identical positions among 286 paired residues. The alignment covers 286 of 302 KT2440 residues. Three histidines at the primary zinc site in the E. coli structure correspond to histidines in KT2440. E. coli Glu59 aligns to KT2440 Pro53. This supports transfer of zinc binding while leaving the exact coordination geometry and affinity in KT2440 open. [Binding and structural study](https://pubmed.ncbi.nlm.nih.gov/18027003/)

| E. coli ZnuA ligand | Aligned KT2440 residue |
| --- | --- |
| Glu59 | Pro53 |
| His60 | His54 |
| His143 | His135 |
| His207 | His199 |

KT2440 ZnuB and E. coli ZnuB (P39832) share 152 identical positions among 259 paired residues. The alignment covers 259 of 260 KT2440 residues. The two proteins have seven predicted membrane spans in their UniProtKB records. Patzer and Hantke measured ATP-dependent high-affinity zinc uptake in E. coli. [Uptake study](https://pubmed.ncbi.nlm.nih.gov/9680209/)

TreeGrafter places KT2440 ZnuB at PTN002412001 in the high-affinity zinc uptake permease subfamily. The target UniProtKB record names the high-affinity ZnuB subfamily (PTHR30477:SF23 in this record). IPR037294 identifies the broader BtuC-like membrane architecture. The zinc assignment comes from the ZnuB subfamily and its characterized homologs. [KT2440 UniProtKB record](../znuB-uniprot.txt)

The sole reference leaf below the KT2440 TreeGrafter node PTN002412001 in PTHR30477 is Pseudomonas aeruginosa PAO1 ZnuB (PA5501, Q9HT72). This donor carries an IMP annotation to GO:0010043 citing Ellison et al. Their mutant growth assay tests the need for ZnuB in zinc-depleted medium. The reporter and DNA-binding measurements of zinc sensing concern Zur. [Donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9HT72) · [Experimental study](https://pubmed.ncbi.nlm.nih.gov/24086521/)

Run `uv run python genes/PSEPK/znuB/znuB-bioinformatics/znu_comparison.py` from the repository root using the PANTHER 19.0 SQLite database built by `just fetch-panther-release`. An optional positional argument supplies its path.
