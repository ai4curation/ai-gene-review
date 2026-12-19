# SAMSP1 notes

## Manual review

Automated deep research was attempted with `just deep-research-falcon ANOGA SAMSP1 --fallback perplexity-lite`, but the configured Falcon and Perplexity providers were unavailable in this runtime. Manual review used the seeded GOA paper, the UniProtKB/Swiss-Prot entry, and the VectorBase candidate table.

SAMSP1 is a secreted mosquito salivary protein with no PANTHER cross-reference in UniProt, so this is a PANTHER family-classification gap rather than a terminal PAINT/IBA propagation gap. Chuang et al. reported that "Recombinant SAMSP1 enhanced sporozoite gliding and cell traversal activity in vitro" and that "SAMSP1 decreased neutrophil chemotaxis in vivo and in vitro", supporting the existing `GO:0051851 host-mediated perturbation of symbiont process` row while leaving the precise molecular activity unresolved [PMID:33306099].

UniProt records curated secretion and sporozoite-associated behavior from the same paper: SAMSP1 "Interacts with the surface of Plasmodium berghei sporozoites", "Enhances sporozoite gliding activity", and "Enhances host hepatocyte traversal by sporozoites" [file:ANOGA/SAMSP1/SAMSP1-uniprot.txt].
