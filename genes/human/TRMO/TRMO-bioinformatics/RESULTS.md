# TRMO substrate-recognition motif in the PANTHER 19.0 tree alignment

We mapped E. coli TrmO residues 194–199 to the one-based columns of `Tree_MSF/PTHR12818.AN.fasta`. Each residue has an unambiguous position when the alignment row is mapped back to the full-length E. coli sequence. The alignment contains one row for each of the 103 leaves in the release tree and spans 316 columns. [TreeGrafter tree and alignment archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [PANTHER full-length sequences](https://data.pantherdb.org/ftp/panther_library/19.0/PANTHER19.0_fasta.tgz)

In columns 269–274, E. coli P28634 has DPRPAY, human Q9BU70 has DPRSVY, and both SF5 sequences (Q54CD3 and F0ZXQ8) have DIRSVR. The two Thermococcus kodakarensis proteins have gaps in all six columns. Q5JED3 (AN171) descends from PTN000302243 and Q5JG53 (AN174) from PTN000302291. The SF5 proteins retain the residues aligned to Asp194 and Arg196, which bacterial mutagenesis implicated in methylation. The alignment alone cannot establish the substrates of the SF5 or archaeal proteins. [Kimura et al.](https://pubmed.ncbi.nlm.nih.gov/25063302/)

From the repository root, use the release database prepared by `just fetch-panther-release` and run `uv run python genes/human/TRMO/TRMO-bioinformatics/alignment.py`.

```text
PTHR12818: 103 leaves, 316 alignment columns
E. coli residues 194–199 map to columns (one-based): 269 270 271 272 273 274
Accession  Organism  Subfamily       Leaf   Leaf PTN      Root child    Window
P28634     ECOLI     PTHR12818:SF0   AN193  PTN000302299  PTN000302291  DPRPAY
Q9BU70     HUMAN     PTHR12818:SF0   AN18   PTN002489838  PTN000302243  DPRSVY
Q54CD3     DICDI     PTHR12818:SF5   AN60   PTN000302281  PTN000302243  DIRSVR
F0ZXQ8     DICPU     PTHR12818:SF5   AN61   PTN000981570  PTN000302243  DIRSVR
Q5JED3     THEKO     PTHR12818:SF0   AN171  PTN000981594  PTN000302243  ------
Q5JG53     THEKO     PTHR12818:SF0   AN174  PTN000981595  PTN000302291  ------
```
