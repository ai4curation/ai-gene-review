# Nucleotide-binding site of PP_1876

The DUF815 profile covers residues 35–288 of the 295-residue PP_1876 sequence. The CDD AAA match spans 79–185 and includes both candidate motifs. InterPro reports an E-value of 4.1 × 10⁻⁹⁷ for PF05673 and 2.0 × 10⁻⁷ for cd00009. The target record uses sequence version 2, which matches the current genomic protein AAN67495.2. [DUF815 match](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF05673/protein/uniprot/Q88LQ3/) · [AAA match](https://www.ebi.ac.uk/interpro/api/entry/cdd/cd00009/protein/uniprot/Q88LQ3/)

The Walker A segment of KT2440 PP_1876 is GSRGTGKS at residues 93–100. It occupies PF05673 match states 60–67, as do GARGTGKS in Paraburkholderia xenovorans Bxe_A0497 (92–99) and GSRGSGKS in Synechocystis Slr0930 (240–247). All three retain the phosphate-contacting lysine and the following serine. A second, Walker B-like segment occupies states 110–115 in all three sequences: ILFCDD in PP_1876 (143–148), VVFCDD in Bxe_A0497 (142–147) and IIFVDD in Slr0930 (290–295). Each has a second aspartate where the usual AAA+ Walker B sequence has a glutamate. This conserved pair of acidic residues leaves room for catalytic activity, but an alignment cannot establish its rate or identify its substrate. The two comparators are same-family proteins with different N-terminal lengths. Neither provides a nucleotide-bound structure.

## Reproduce the alignment

Use PyHMMER 0.12.1 and the repository's Biopython installation. The script counts native residues and HMM match states separately. PF05673.21 is the profile used here.

```sh
mkdir -p inputs
curl -fsSL 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF05673?annotation=hmm' -o inputs/PF05673.hmm.gz
for acc in Q13U03 Q55502; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/${acc}.txt" -o "inputs/${acc}.txt"
done
python check_motifs.py inputs/PF05673.hmm.gz ../PP_1876-uniprot.txt inputs/Q13U03.txt inputs/Q55502.txt
```

## KT2440 expression

RS-counts.csv preserves the header and PP_1876 record from the deposited ribosome-profiling matrix. The notebook reads RS-counts.csv as Ribo-Seq. The counts from glucose-grown cultures show translation of this locus. The product name in the matrix is an annotation. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)
