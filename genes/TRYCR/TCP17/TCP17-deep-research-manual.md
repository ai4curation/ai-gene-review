# TCP17 / O96876 manual deep-research fallback

## Summary

TCP17 is a small 160-residue *Trypanosoma cruzi* protein described in 1998 as a
new member of the conserved YER057c family and as the neighbor of the
ABC-transporter gene `tcpgp2`. Robello et al. raised a polyclonal antibody
against recombinant TCP17 and used it to detect the protein in epimastigotes,
with no protein detected in amastigote or trypomastigote forms in their western
blots. Their immunofluorescence and immunoelectron microscopy data suggested
that TCP17 was broadly distributed in the cell, with enriched signal on the
external side of the plasma membrane, the Golgi complex, and cytoplasmic
vacuoles.

## Function and family context

No molecular function or biological process has been experimentally assigned to
TCP17; the 1998 discovery paper explicitly left its physiological function
unknown. UniProt classifies O96876 in InterPro `IPR013813`, Pfam `PF14588`,
PANTHER `PTHR43760:SF1`, and the YjgF-like structural superfamily, but the
available T. cruzi literature does not show whether TCP17 is a reactive-imine
deaminase, an endoribonuclease-like protein, a chorismate-mutase-like protein,
or a protein with a different kinetoplastid activity.

## Annotation implications

The existing experimental cytoplasm annotation is supported as a broad
cellular-component claim, but it is not specific enough to be a core eukaryotic
location. UniProt's `SUBCELLULAR LOCATION: Cytoplasm` line is a restatement of
the same paper, so its SubCell-derived GOA row should receive the same
non-core verdict. Because the protein's direct activity is unknown, no
molecular-function or biological-process term should be proposed without new
biochemical or genetic evidence.
