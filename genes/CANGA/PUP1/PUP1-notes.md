# C. glabrata PUP1 notes

## Scope

PUP1 is the PDR1-upregulated C. glabrata ORF CAGL0M12947g. The current GOA file
contains direct and UniProtKB-SubCell mitochondrial localization rows plus root
molecular-function and biological-process ND rows. The UniProt record has no
PANTHER cross-reference, the fetched gene has no PANTHER family, and CANGA has no
PAINT IBA rows in GOA.

## Primary evidence

- Ferrari et al. 2011 found that only CDR1 and PUP1 were upregulated at least
  twofold by every tested gain-of-function PDR1 allele. Pup1-GFP colocalized with
  MitoTracker Red in the azole-resistant isolate DSY565, supporting mitochondrial
  localization [PMID:21408004].
- PUP1 has two predicted transmembrane helices in the UniProt record. The direct
  mitochondrial colocalization plus the sequence topology support mitochondrial
  membrane localization, although the Ferrari et al. microscopy did not resolve the
  submitochondrial membrane compartment [file:genes/CANGA/PUP1/PUP1-uniprot.txt;
  PMID:21408004].
- Ferrari et al. deleted PUP1 in azole-susceptible DSY562 and azole-resistant
  DSY565 backgrounds. In the DSY565 background, PUP1 deletion reduced mouse
  survival and reduced kidney and spleen fungal burdens, and the wild-type PUP1
  reversion restored virulence and tissue colonization [PMID:21408004].
- The same paper expressed PUP1 from the strong TDH3 promoter in a pdr1 deletion
  background. PUP1 overexpression increased tissue burden, but it was not sufficient
  to reproduce the full survival phenotype of PDR1 gain-of-function isolates
  [PMID:21408004].

## Annotation decisions

- Keep `GO:0003674 molecular_function` ND as a true gap. PUP1 has a direct
  mitochondrial membrane localization and a host-interaction phenotype, but neither
  Ferrari et al. nor the reviewed UniProt record identifies a molecular activity.
- Accept both mitochondrial component rows. Ferrari et al. directly localized
  Pup1-GFP to MitoTracker-positive mitochondria, and the two predicted transmembrane
  helices support the mitochondrial membrane sub-compartment.
- Remove `GO:0008150 biological_process` ND as stale and propose `GO:0051701
  biological process involved in interaction with host`. PUP1 deletion reduces
  virulence and tissue burden in mice and the wild-type gene rescues those
  phenotypes.
