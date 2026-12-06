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
  submitochondrial membrane compartment [file:CANGA/PUP1/PUP1-uniprot.txt;
  PMID:21408004].
- Ferrari et al. deleted PUP1 in azole-susceptible DSY562 and azole-resistant
  DSY565 backgrounds. PUP1 deletion lowered kidney colonization in DSY562 and
  lowered survival and kidney/spleen tissue burden in DSY565; reintroducing
  wild-type PUP1 restored the DSY565 survival and tissue-colonization phenotypes
  [PMID:21408004].
- The same paper expressed PUP1 from the strong TDH3 promoter in a pdr1 deletion
  background. PUP1 overexpression increased tissue burden, but it was not sufficient
  to reproduce the full survival phenotype of PDR1 gain-of-function isolates
  [PMID:21408004].
- Vale-Silva et al. 2013 tested PDR1 gain-of-function effects on macrophage uptake
  and host-cell adherence. The local cache is abstract-only and does not name PUP1;
  UniProt cites this paper for a PUP1/CDR1 disruption phenotype in the DSY565
  background, but no direct Pup1 molecular activity can be verified from the
  abstract [PMID:23460523].
- Paul et al. 2014 and Tian et al. 2018 are Pdr1-regulation papers that UniProt
  cites for PUP1 induction. Their accessible abstracts cover Pdr1 promoter binding
  and C-terminal Pdr1 regulation, respectively, rather than a Pup1 molecular
  function [PMID:25199772; PMID:29648590].

## Annotation decisions

- Keep `GO:0003674 molecular_function` ND as a true gap. PUP1 has a direct
  mitochondrial membrane localization and host-colonization phenotypes, but Ferrari
  et al. and the accessible Pdr1 papers identify Pup1 mitochondrial localization,
  PDR1-dependent regulation, host-cell interaction phenotypes, and tissue-burden
  phenotypes, but they do not identify a direct PUP1 molecular activity.
- Accept both mitochondrial component rows. Ferrari et al. directly localized
  Pup1-GFP to MitoTracker-positive mitochondria, and the two predicted transmembrane
  helices support the mitochondrial membrane sub-compartment.
- Accept `GO:0008150 biological_process` ND as a true gap. CGD reasserted a
  biological-process ND row in 2026 after curating the 2011 mitochondrial IDA row
  from Ferrari et al.; that remains defensible because the deletion and
  overexpression phenotypes demonstrate a requirement upstream of tissue burden
  rather than a specific host-interaction step.
