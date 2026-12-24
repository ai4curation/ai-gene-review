# Zinc contacts and conservation in LACTB2

## Structure

In PDB 4AD9 chain A, H199 NE2 is 2.141 Å from zinc A1000. The nearest E118 carboxylate oxygen to zinc A1001 is OE2 from chain C, at 2.804 Å. E118 on chain A is 27.697 Å from A1000 and 27.703 Å from A1001. The contact with chain C is a crystal contact. It does not establish that E118 coordinates the two metals in a soluble monomer. Figure 3C compares six conserved coordinating residues with CPSF73. The UniProt record separately lists eight positions for zinc binding. [Coordinate-derived distances](zinc-distances.tsv) · [4AD9](https://www.rcsb.org/structure/4AD9) · [Figure 3C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4770246/) · [UniProt Q53H82](https://www.uniprot.org/uniprotkb/Q53H82/entry)

Levy et al. also grouped Glu118 with surface substitutions distant from the predicted active site. In the same study Asp81 coordinated one zinc ion and Asp164 bridged the two. The D81A and D164A cleavage assays therefore probe positions in the metal center. [Levy et al., Figure 7 and accompanying Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4770246/)

## Animal alignment

Twelve of the 31 reference proteins below PTN001138588 match all eight human UniProt zinc-binding feature positions. H199 matches in all 31. At E118, 12 retain glutamate, 18 have another residue and A7SNX1 has a gap. A7SNX1 also has a gap at D164. Thirty of the 31 match all seven human positions with a side-chain contact to zinc within chain A. Residue conservation measures sequence identity. It cannot establish an RNA substrate or the chemistry of the product ends in another species. [Per-leaf residues and counts](aligned-sites.tsv)

## Reproduction

Run `just reproduce` in this directory with the repository Python environment on PATH and the PANTHER 19.0 release database available. A clean installation can obtain the database with `just fetch-panther-release` at the repository root. To use an existing database at a different location, pass its path to the recipe. The script accepts a local compressed coordinate file with `--cif`; otherwise it fetches 4AD9 from RCSB.

- The structure input was RCSB 4AD9, revision 2024-05-08. The SHA-256 of the compressed coordinate file was `7fdd93c5c8e14fdcfd87338ab3a4d06f84e91adf65f0fc75702c291dd33a79c2`. The distance table reports the closest side-chain nitrogen, oxygen or sulfur for every annotated position in every deposited copy of the protein relative to each zinc on author chain A, using model 1. The within-chain comparison uses an inclusive 3 Å cutoff. [RCSB mmCIF](https://files.rcsb.org/download/4AD9.cif.gz)
- The script reads the eight zinc features from the accompanying Swiss-Prot record, Q53H82 sequence version 2. It maps their canonical positions into the PANTHER 19.0 family alignment and selects the leaves below PTN001138588 from the matching tree. The column headers give canonical residue and one-based alignment column. A gap is recorded explicitly and counts as a nonmatch. [UniProt input](../LACTB2-uniprot.txt) · [PANTHER TreeGrafter release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/)
- [x] The program computes distances, columns and counts from the inputs. The site list comes from the UniProt feature table.
- [x] Freshly downloaded and locally supplied coordinates produced byte-identical tables. Changing the zinc chain to B and the node to the bilaterian child PTN000566101 produced a distinct contact table and a 28-leaf alignment.
