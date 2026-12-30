# CpPyK sequence and metal contacts

The complete 526-residue protein sequence deposited in 6P0Y matches the final 526 residues of Q5CSM7 version 129. The archive flags the N-terminus of its 532-residue sequence as incomplete. This comparison establishes the identity of the assayed catalytic region. It leaves the native translation start open.

Both protein chains of 6P0Y have direct protein–potassium contacts in the deposited metal coordination table. In 6P0Y the deposited magnesium contacts involve ADP and water. Neither protein chain contributes a direct magnesium contact in that table. The glutamate and aspartate that directly coordinate magnesium in chain A of Leishmania mexicana 3HQP align to glutamate and aspartate in CpPyK. The homolog comparison supports a second, protein-coordinated divalent-metal site by inference. The comparison does not establish its occupancy in CpPyK.

The script reads the two deposited mmCIF files, using polymer sequence numbering, and aligns their canonical sequences with global BLOSUM62 scoring and affine gap penalties. Run `python compare_structures.py` in this directory. The last column of the alignment output uses the archived Iowa II sequence numbering.

```text
6P0Y matches Q5CSM7 residues 7–532 exactly.
6P0Y chain A direct protein contacts to K: [('ASN', 76), ('SER', 78), ('ASP', 109), ('THR', 110)]
6P0Y chain A direct protein contacts to MG: []
6P0Y chain B direct protein contacts to K: [('ASN', 76), ('SER', 78), ('ASP', 109), ('THR', 110)]
6P0Y chain B direct protein contacts to MG: []
3HQP GLU 241 aligns to Q5CSM7 E 278.
3HQP ASP 265 aligns to Q5CSM7 D 302.
```

[ADP-bound Iowa II CpPyK, 6P0Y](https://www.rcsb.org/structure/6P0Y) · [L. mexicana pyruvate kinase, 3HQP](https://www.rcsb.org/structure/3HQP) · [UniSave entry 129](https://rest.uniprot.org/unisave/Q5CSM7?format=txt&versions=129)
