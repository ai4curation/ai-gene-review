# MRPS21 database and structure cross-checks

The [curation journal](MRPS21-notes.md) records the primary experiments and their limitations. Three database comparisons address how to interpret those experiments.

## Structure sequence versus sample organism

In both deposited human particles chain AQ carries Arg at canonical human Cys50. PDBe maps 3J9M to P82921 and 7QI4 to A0A2J8VEN6; both have human sample provenance. The distances use the deposited atoms at the unchanged Lys47 and Arg52. [PDBe 3J9M](https://www.ebi.ac.uk/pdbe/entry/pdb/3j9m) · [PDBe 7QI4](https://www.ebi.ac.uk/pdbe/entry/pdb/7qi4) · [Sequence comparisons](MRPS21-bioinformatics/mappings.tsv)

## Reactome participant and compartment

The eleven [Reactome paths](MRPS21-bioinformatics/participants.tsv) identify human P82921 through 28S complex R-HSA-5368239. Each event describes the location of the assembled particle.

## Ape orthology and protein classification

Ensembl Compara identifies the canonical 87-residue chimpanzee and gorilla proteins as one-to-one orthologs of human MRPS21. Their subfamily changes between PANTHER 19.0 and the current UniProt assignments, while the two 77-residue proteins in SF10 map to different loci. [Locus and orthology comparison](MRPS21-bioinformatics/orthology.tsv)
