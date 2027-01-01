# PP_1392 cofactor and substrate contacts

PDB 3H2S contains the NADPH-bound LSEI_0698 protein of Lactobacillus casei ATCC 334 expressed in Escherichia coli BL21(DE3)+MAGIC from PET21-23C. The deposited construct has a C-terminal expression tag. Chain A carries NADPH (NDP). Human BLVRB chain A in 1HE4 carries both NADP+ (NAP) and FMN. [3H2S](https://www.rcsb.org/structure/3H2S) · [1HE4](https://www.rcsb.org/structure/1HE4) · [Human BLVRB structure paper](https://pubmed.ncbi.nlm.nih.gov/11224564/)

In the L. casei ATCC 334 complex (3H2S), 21 of 24 NADPH-contacting positions map to PP_1392 and 11 are identical. Three of the four contacts to the adenosine 2′-phosphate retain their identities (Thr9/Thr10, Arg32/Arg33 and Asp33/Asp34), while Lys36 maps to Thr37. The target and LSEI_0698 share 173 occupied PF13460 profile columns with 49 identities.

In human BLVRB (1HE4), 23 of 25 NADP+-contacting positions map to PP_1392 and seven are identical. Two of the four phosphate contacts are identical (Thr12/Thr10 and Arg35/Arg33), while Arg39 and Arg78 map to Thr37 and Ser74. The target and human BLVRB share 168 occupied columns with 40 identities. Of ten human FMN-contacting positions, nine map through the profile and two are identical. The contact comparison supports conservation of the phosphate pocket more strongly than conservation of the flavin pocket. A conserved arginine supports recognition of a phosphate group. Two of ten contacts in an FMN complex need not represent all interactions with unphosphorylated riboflavin or another CH-NH substrate. The structures allow no estimate of the relative affinities of the two cofactors in KT2440.

## Reproduction

Run the commands below in this directory with the repository environment (PyHMMER 0.12.1). compare_sites.py aligns the current canonical sequences to PF13460.14 and counts protein residues with any heavy atom within 4 Å of a ligand heavy atom in chain A. It maps residues in profile match columns and checks the coordinate residue identities against the reference sequences. The phosphate calculation uses P2B, O1X, O2X and O3X. Target and bacterial sequences are version 1 and human BLVRB is version 3.

```sh
mkdir -p inputs
curl -fsSL 'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF13460?annotation=hmm' -o inputs/PF13460.hmm.gz
for accession in Q03B84 P30043; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/${accession}.txt" -o "inputs/${accession}.txt"
done
for entry in 3H2S 1HE4; do
    curl -fsSL "https://files.rcsb.org/download/${entry}.pdb" -o "inputs/${entry}.pdb"
done
python compare_sites.py inputs/PF13460.hmm.gz ../PP_1392-uniprot.txt inputs/Q03B84.txt inputs/P30043.txt inputs/3H2S.pdb inputs/1HE4.pdb
```

## TreeGrafter placement

In the release 19 tree, PTN000385463 has two Bradyrhizobium diazoefficiens leaves, Q89V04 and Q89I04. Its path from the family root is PTN001030386, PTN000385464, PTN000385467, PTN000385463. Human BLVRB is on a different branch under the same root. In the archived [family tree](https://archive.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR43355), Q88N24 is absent as a reference leaf. The imported WITH identifies its graft. The release 20 tree retains these node paths and both bacterial leaves, although its graft-node label is SF9. The accession-level UniProt record and release 19 graft node are labelled SF2. The placement here uses persistent node IDs. The family PAINT table places GO:0016646 at the root with human P30043 as seed, and GO:0042602 at the eukaryotic node PTN000385405 with the same seed. The root placement supplies evidence for a broader inherited activity. The two Bradyrhizobium reference proteins carry GO:0016646 by IBA and supply no independent reaction measurement.

## Native expression

RS-counts.csv contains the original header and PP_1392 line from the glucose-grown KT2440 ribosome-profiling experiment. The analysis notebook loads this matrix for Ribo-Seq. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)
