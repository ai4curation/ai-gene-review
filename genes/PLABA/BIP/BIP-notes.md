# BIP notes

## Evidence summary

`BIP_PLABA` (A0A509AJG0; PBANKA_0818900) is the reviewed 651 aa
*Plasmodium berghei* ANKA Hsp70-family endoplasmic-reticulum chaperone.
UniProt predicts an N-terminal signal peptide and a C-terminal ER-retrieval
motif, transfers the EC 3.6.4.10 ATPase reaction and multiple ATP-binding sites
from human HSPA5, and places the protein in PANTHER family `PTHR19375`.

PMID:29241041 is full text in the repository cache. Zhang et al. used a
conserved anti-PfBiP antibody to detect P. berghei BIP, showed that the
transmembrane eIF2alpha kinase PK4 localizes to the BiP-marked parasite ER, and
detected PK4 in a BIP-containing complex in blood-stage parasites. Artemisinin
treatment displaced BIP from PK4 as PK4 oligomerized and autophosphorylated.
This directly supports PK4 binding and a PK4-associated ER-membrane pool of
BIP, but the paper did not perturb BIP itself, so it does not by itself prove
that BIP controls eIF2alpha phosphorylation or artemisinin-induced latency.

## PANTHER and PAINT

A0A509AJG0 maps to PANTHER family `PTHR19375`, whose reviewed PAINT table
asserts ATP hydrolysis activity, protein folding chaperone and heat shock
protein binding at the broad Hsp70 node `PTN000452648`, and ER lumen,
endoplasmic reticulum chaperone complex, endoplasmic reticulum unfolded protein
response and ERAD pathway at the eukaryotic BiP node `PTN001834223`.

`just paint-losses PLABA BIP` reports:

> PTHR19375: A0A509AJG0 is not a leaf of this tree; losses not checked.
> No IRD or IKR loss on this gene's lineage.

The PLABA terminal-IBA export issue remains relevant for BIP, but this gene also
has a family-specific blocker: the reviewed P. berghei Swiss-Prot entry is
classified by PANTHER but is not a leaf in the current PAINT tree. A candidate
PAINT request is to add A0A509AJG0 as a P. berghei leaf in the BiP branch and
propagate the sound Hsp70 ATP hydrolysis/protein folding chaperone assertions
and the BiP-node ER lumen, ER chaperone complex, UPR and ERAD assertions whose
placement remains valid in Apicomplexa.
