# Ligand sites in PTHR14650

All 28 PANTHER 19.0 leaf sequences carry H, D, H and R at the columns aligned to human Q6PK18 His230, Asp232, His288 and Arg298, respectively. The first three positions are the predicted iron ligands and the fourth is the predicted 2-oxoglutarate contact on UniProtKB Q6PK18, sequence version 2. The two stramenopiles and both sea urchin paralogs retain all four. No substrate or ascorbate contact was assayed. Human alternative splice products are outside the leaf alignment.

Run from the repository root against the PANTHER 19.0 release database. The script locates each annotated human position by its unique five-residue sequence in the alignment and reports every leaf.

```sh
python interpro/panther/PTHR14650/PTHR14650-bioinformatics/check_sites.py .cache/panther_release/PANTHER19.0.sqlite
```

```text
MSA SHA256 d95e5d34899c951e362fd33f44a8fd86977db51693ca8eec689dac0674ccde95
One-based alignment columns 234 236 292 302
AN14 HUMAN|HGNC=26174|UniProtKB=Q6PK18 HDHR
AN15 PANTR|Ensembl=ENSPTRG00000009802.6|UniProtKB=H2QE51 HDHR
AN16 GORGO|Ensembl=ENSGGOG00000001580.3|UniProtKB=A0A2I2YZK9 HDHR
AN17 MACMU|Ensembl=ENSMMUG00000056911.1|UniProtKB=F6QPC2 HDHR
AN19 MOUSE|MGI=MGI=1913429|UniProtKB=Q9D136 HDHR
AN20 RAT|RGD=1305007|UniProtKB=Q5M843 HDHR
AN24 BOVIN|Ensembl=ENSBTAG00000018172.5|UniProtKB=E1BJS1 HDHR
AN25 PIG|Ensembl=ENSSSCG00000032116.3|UniProtKB=I3LIQ1 HDHR
AN26 HORSE|Ensembl=ENSECAG00000018725.4|UniProtKB=F7AVU3 HDHR
AN28 FELCA|Ensembl=ENSFCAG00000018066.5|UniProtKB=M3WPJ4 HDHR
AN29 CANLF|Ensembl=ENSCAFG00845006903.1|UniProtKB=A0A8I3N725 HDHR
AN31 CHICK|Ensembl=ENSGALG00010029153.1|UniProtKB=A0A8V1AGA3 HDHR
AN32 ANOCA|Ensembl=ENSACAG00000016853.4|UniProtKB=G1KT75 HDHR
AN34 XENLA|Gene=ogfod3.L|UniProtKB=A0A1L8EUM1 HDHR
AN35 XENTR|Xenbase=XB-GENE-6457975|UniProtKB=Q5XGE0 HDHR
AN38 ORYLA|Ensembl=ENSORLG00000027548.1|UniProtKB=A0A3B3IFC1 HDHR
AN39 DANRE|ZFIN=ZDB-GENE-081022-180|UniProtKB=B3DIJ1 HDHR
AN40 LEPOC|Ensembl=ENSLOCG00000011795.1|UniProtKB=W5N1K6 HDHR
AN41 CIOIN|Ensembl=ENSCING00000003987.3|UniProtKB=F6Z227 HDHR
AN42 BRAFL|Gene=LOC118429638|UniProtKB=A0A9J7NAT7 HDHR
AN44 STRPU|EnsemblGenome=LOC576155|UniProtKB=A0A7M7NVF1 HDHR
AN45 STRPU|EnsemblGenome=LOC115923558|UniProtKB=A0A7M7NR53 HDHR
AN48 ANOGA|EnsemblGenome=AGAP009177|UniProtKB=A0A1S4H0A6 HDHR
AN49 TRICA|EnsemblGenome=TC011543|UniProtKB=D6W6D1 HDHR
AN50 DAPPU|EnsemblGenome=DAPPUDRAFT_303086|UniProtKB=E9FU94 HDHR
AN51 NEMVE|EnsemblGenome=NEMVEDRAFT_v1g105050|UniProtKB=A7S591 HDHR
AN53 THAPS|EnsemblGenome=THAPS_7155|UniProtKB=B5YNH8 HDHR
AN54 PHYRM|Gene=H3GC84_PHYRM|UniProtKB=H3GC84 HDHR
Counts {'HDHR': 28}
```
