# Aedes aegypti FHIP (AAEL005291)

## Mosquito record and literature search

The reviewed UniProt entry Q17AI4 encodes a 1,042-residue protein with the FHIP family, C-terminal and KELAA signatures (IPR019384, IPR045669 and IPR045668). UniProt assigns protein existence by homology. Q17AI4 and Drosophila CG3558 (Q9VQK0) share PTHR21705:SF11. Human FHIP1B (Q8N612) and FHIP2A (Q5W0V3) fall in SF4 and SF10, respectively. The mosquito GOA export has no annotation rows. [Mosquito UniProt record](AAEL005291-uniprot.txt) · [Fly CG3558](https://www.uniprot.org/uniprotkb/Q9VQK0/entry) · [Human FHIP1B](https://www.uniprot.org/uniprotkb/Q8N612/entry) · [Human FHIP2A](https://www.uniprot.org/uniprotkb/Q5W0V3/entry)

On 2026-12-25, Europe PMC title/abstract searches covered the identifiers `AAEL005291 OR Q17AI4` and the species/name combination `"Aedes aegypti" AND (FHIP OR FAM160 OR CG3558)`. Neither search returned a title or abstract identifying an assay of AAEL005291. I also searched the homolog names and read the primary studies below. The Falcon and Perplexity research providers were unavailable.

## Evidence for transfer

- Human FTS purification recovered FHIP with Hook proteins. [PMID:18799622](https://pubmed.ncbi.nlm.nih.gov/18799622/), “a previously uncharacterized 107-kDa protein, FTS and Hook Interacting Protein (FHIP)”.
- The fly Rab5 affinity screen recovered CG3558 alongside the two other FHF components. Co-isolation leaves open which protein contacts Rab5. [PMID:25453831](https://pubmed.ncbi.nlm.nih.gov/25453831/), “Hook, and its binding partners AKTIP (Cbx) and FAM160A2 (CG3558)”.
- Reconstituted human dynein/dynactin/FHF complexes moved on microtubules. [PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/), “no other proteins are required for their formation or movement on microtubules”.
- The human FHIP1B complex associates with early endosomes and the FHIP2A complex with ER-to-Golgi intermediates. [PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/), “associate with early endosomes via a direct interaction between FHIP1B and Rab5B” and “FHIP2A and Hook2 mediate transport of Rab1A-associated ER-to-Golgi transport intermediates”.
- Human FHIP2A binds Rab1A directly when recruited at a membrane. [PMID:41493270](https://pubmed.ncbi.nlm.nih.gov/41493270/), “Rab1A can bind directly to the FHIP2A subunit of the FHF complex” and “recruitment requires coincident binding to the membrane”.

The shared inference for AAEL005291 is a contribution to FHF adaptor activity during transport along microtubules. The available evidence leaves the mosquito cargo, Rab specificity and compartment open.

## Candidate PAINT request

Assess whether FHF complex membership (GO:0070695) can be propagated to the CG3558-related insect subfamily. The August 2026 PAINT export lacked an Aedes reference leaf. Human FHIP1B carries an IBA for the complex through PTN002729589. That human assignment alone does not establish a gain ancestral to SF11. The fly association above provides an insect-side observation for a curator to evaluate. [Project coverage diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [FHIP1B QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8N612&goId=GO%3A0070695)
