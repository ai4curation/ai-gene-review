# ATP contacts in the Arabidopsis chloroplast import motor

In the ATP-bound Arabidopsis model 8XKU, neither of the two modeled ATP molecules has a protein heavy atom from Ycf2 (chain D) within 4 Å. ATP A 902 contacts chains A (FtsHi4) and F (FtsHi2). ATP B 1103 contacts chains A and B (FtsH12). The companion apo model 8XKV contains no modeled ATP. These are counts of resolved ligands in two reconstructions. They cannot exclude transient occupation of a Ycf2 nucleotide site or measure hydrolysis.

Liang et al. deposited the Arabidopsis motor coordinates used here. [PMID:39197452 "Here, we present the structures of the Ycf2-FtsHi and TIC complexes from Arabidopsis and an ultracomplex formed between them from Pisum."] [ATP-bound structure](https://www.rcsb.org/structure/8XKU) · [Apo structure](https://www.rcsb.org/structure/8XKV)

## Reproduce the check

From this folder, run the commands below with an output directory outside the checkout. The recipe downloads the deposited mmCIF and runs the script with the repository's Biopython dependency (tested with 1.85).

```sh
just contacts 8xku /tmp/ycf2-coordinates
just contacts 8xkv /tmp/ycf2-coordinates
```

The script enumerates ATP residues in the first coordinate model, then searches for standard amino acid residues with a heavy atom within 4 Å of a ligand heavy atom. Chain and residue identifiers use the authors' numbering. The criterion includes contacts across subunit interfaces. It makes no assignment of catalytic activity.

```text
8xku.cif.gz: 2 modeled ATP molecules
ATP A 902: protein chains within 4 Å: A, F
ATP B 1103: protein chains within 4 Å: A, B
8xkv.cif.gz: 0 modeled ATP molecules
```
