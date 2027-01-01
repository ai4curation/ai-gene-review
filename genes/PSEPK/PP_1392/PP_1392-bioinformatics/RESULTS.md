# PP_1392 cofactor and substrate contacts

PDB 3H2S contains the NADPH-bound LSEI_0698 protein of Lactobacillus casei ATCC 334 expressed in Escherichia coli BL21(DE3)+MAGIC from PET21-23C. The deposited construct has a C-terminal expression tag. Chain A carries NADPH (NDP). Human BLVRB chain A in 1HE4 carries both NADP+ (NAP) and FMN. [3H2S](https://www.rcsb.org/structure/3H2S) · [1HE4](https://www.rcsb.org/structure/1HE4) · [Human BLVRB structure paper](https://pubmed.ncbi.nlm.nih.gov/11224564/)

In the L. casei ATCC 334 complex (3H2S), 21 of 24 NADPH-contacting positions map to PP_1392 and 11 are identical. The target and LSEI_0698 share 173 occupied PF13460 profile columns with 49 identities. In human BLVRB (1HE4), 23 of 25 NADP+-contacting positions map to PP_1392 and seven are identical. The target and human BLVRB share 168 occupied columns with 40 identities. Of ten human FMN-contacting positions, nine map through the profile and two are identical. The FMN contacts sample one substrate bound by the human enzyme.

## Adenosine 2′-phosphate contacts

In the L. casei structure, four residues contact the adenosine 2′-phosphate through side chains and zero through the main chain. Three side-chain identities are retained, but only Thr9 and Arg32 of the three residues with side-chain N/O contacts to phosphate oxygen are conserved in PP_1392. In human BLVRB, four residues contact the 2′-phosphate through side chains and zero through the main chain. All four have a side-chain nitrogen or oxygen within 4 Å of a phosphate oxygen. Two are conserved in PP_1392 (Thr12/Thr10 and Arg35/Arg33). The table gives the shortest side-chain heavy-atom distance and the shortest side-chain N/O to phosphate O distance for each residue in chain A. No residue has both a main-chain and a side-chain contact.

| Structure | Reference → PP_1392 | Closest pair (Å) | Closest N/O to O (Å) |
| --- | --- | --- | --- |
| 3H2S | Thr9 → Thr10 | OG1–O1X 2.48 | OG1–O1X 2.48 |
| 3H2S | Arg32 → Arg33 | NH2–O3X 2.87 | NH2–O3X 2.87 |
| 3H2S | Asp33 → Asp34 | CB–O2X 3.82 | None within 4 Å |
| 3H2S | Lys36 → Thr37 | NZ–O2X 2.84 | NZ–O2X 2.84 |
| 1HE4 | Thr12 → Thr10 | OG1–O1X 2.43 | OG1–O1X 2.43 |
| 1HE4 | Arg35 → Arg33 | NH2–O3X 3.07 | NH2–O3X 3.07 |
| 1HE4 | Arg39 → Thr37 | CD–O1X 3.22 | NE–O1X 3.90 |
| 1HE4 | Arg78 → Ser74 | NH2–O1X 2.59 | NH2–O1X 2.59 |

PP_1392 retains one of two basic contacts in 3H2S and one of three in 1HE4. In recombinant human BLVRB, replacing Arg35 with alanine raised the apparent Km for NADPH from 2.4 to 59 µM. This makes the aligned Arg33 relevant, but the human experiment does not test a pocket also lacking the other basic contacts. In 3H2S Asp33 follows the β-strand ending at Val31. PP_1392 Asp34 aligns there, at a potential specificity site for the unphosphorylated adenosine ribose. In 3H2S the only phosphate contact from Asp33 is its Cβ carbon. The aspartate is thus compatible with occupancy by NADPH in that homolog, without supplying a polar contact to the phosphate. Yeast alcohol dehydrogenase provides an independent precedent for an aspartate favoring NAD, in a different protein family. The structures establish which ligands occupy the homologs. The inferred KT2440 function is dinucleotide binding, with NAD(H) and NADP(H) both plausible. [Human BLVRB kinetics](https://pubmed.ncbi.nlm.nih.gov/27897348/) · [Yeast coenzyme specificity](https://pubmed.ncbi.nlm.nih.gov/2054345/)

## Reproduction

Run the commands below in this directory with the repository environment (PyHMMER 0.12.1). compare_sites.py aligns the current canonical sequences to PF13460.14 and counts protein residues with any heavy atom within 4 Å of a ligand heavy atom in chain A. It maps residues in profile match columns and checks the coordinate residue identities against the reference sequences. The phosphate calculation uses P2B, O1X, O2X and O3X. Protein atoms N, CA, C, O and OXT are main-chain atoms. The polar-contact count requires side-chain N or O within 4 Å of a phosphate oxygen and counts each residue once. Target and bacterial sequences are version 1 and human BLVRB is version 3.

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
