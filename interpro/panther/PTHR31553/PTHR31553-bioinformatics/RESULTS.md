# PTHR31553: ubiquitin-binding residues and the SF4 subfamily

Script: `uban_check.py` (output in `uban_check.out`). It reads the PANTHER 19.0
PTHR31553 tree and alignment from the local release database and reports, for every
leaf, the residue at the alignment column of selected human NEMO (Q9Y6K9, sequence
version 2) positions, in each protein's own numbering.

## Positions read

- UBAN (CC2-LZ) positions where substitution nearly abolished tandem di-ubiquitin
  binding in Lo et al. 2009 (PMID:19185524): V300, I307, Y308, D311, F312, E315, Q317,
  A323. L329 is added because the L329P mutant is ubiquitin-binding defective
  (PMID:18287044).
- The four zinc ligands of the C-terminal CCHC NOA-type zinc finger: C397, C400, H413,
  C417, the Cys/His ligands of the zinc finger. UniProt lists them as zinc-binding
  sites on Q9Y6K9; that record is cached with the IKBKG gene review, not on this branch,
  and the alignment table here shows the residues themselves.

## UBAN and zinc finger

- D311, F312 and E315 are kept in every NEMO, optineurin and Kenny-type sequence in the
  family except one cat NEMO model (M3W173, 874 residues, 18% identity to human NEMO),
  which also misaligns at the neighbouring positions. Ticks' Y450 at the F312 column is
  the only other change at these three.
- Fly Kenny (Q9GYV5) has I276, Y277, D280, F281, E284 and A292 at the I307, Y308,
  D311, F312, E315 and A323 columns, the same residues as human NEMO. It differs at
  three columns: G269 at V300, A286 at Q317 and Y298 at L329. Every amniote and teleost
  optineurin also has Ala at the Q317 column (the four Xenopus optineurins have Ser), and
  human optineurin, which has Ala there, binds K63-linked chains (PMID:17702576), so Ala
  there is compatible with binding.
- All eight invertebrate SF1 leaves keep D311, F312 and E315 except the tick (Y450 at
  the F312 column), so the conservation is not Kenny alone.
- Kenny keeps all four zinc ligands (C363, C366, H379, C383), as do the optineurins.
  The Ciona sequence and one chicken NEMO model have no residue at these columns.

So the residues that make the ubiquitin-binding surface of NEMO are conserved in Kenny,
which supports placing K63-linked polyubiquitin binding at the bilaterian root. No
binding assay on Kenny is known to us; this is conservation, not a measurement.

## SF4

PTHR31553:SF4 ("CCHC NOA-type domain-containing protein") has two leaves, chimpanzee
A0A2I3SHW7 and gorilla A0A2I2YCG4. The last section of `uban_check.out` gives their
lineage: they join at a Homininae speciation node (PTN004838599), which sits under a
duplication node (PTN002835064) whose other leaves are the human, chimpanzee and gorilla
NEMO orthologs, under the Catarrhini speciation node PTN001268364. Both are 98 to 99 percent identical to human NEMO over the aligned
columns, have all the UBAN and zinc-finger residues above, and have no residue aligned
to human NEMO residues 8 to 62 in the family alignment (the start of the IKK-binding region,
44 to 111). They are recent hominine copies of NEMO, not a divergent subfamily; the
CCHC NOA-type zinc finger in their name is the same one that NEMO and optineurin carry.
Whether they are expressed is not known here.
