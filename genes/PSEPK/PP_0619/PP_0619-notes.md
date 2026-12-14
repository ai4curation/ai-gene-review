# PP_0619 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0619` seeded an empty local GOA file and the UniProt record; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0619 is curated as the exported solute-binding protein of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. The Tat signal, `IPR051010` BCAA transport family, `IPR028081` leucine-binding domain, and `IPR028082` periplasmic binding protein family support periplasmic amino-acid binding.
- No GOA rows existed. New rows are conservative: generic amino acid binding, periplasmic space, BCAA transporter contribution, BCAA transport, and membership in the substrate-binding subunit-containing ABC transporter complex.

## 2026-12-14 ortholog evidence

KT2440 PP_0619 and Pseudomonas aeruginosa PAO1 BraC (P21175) share 96 identical residues across 343 aligned residue pairs. Counts come from a global alignment of the full-length UniProt sequences with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The pairs exclude gaps. [Reviewed BraC annotation](../../PSEAE/braC/braC-ai-review.yaml)

Hoshino and colleagues reconstituted transport with the five P. aeruginosa Bra components. The complex transported leucine, alanine and threonine, and leucine uptake required internal ATP. The KT2440 five-gene locus supports transfer of the subunit roles. Its individual substrate affinities have not been measured. [Reconstitution study](https://pubmed.ncbi.nlm.nih.gov/1400443/)

BraC (PA1074) bound the five LIVAT amino acids in the purified-protein ITC assay. PP_0619 belongs to PTHR30483, with a natural-amino-acid transporter binding-protein subfamily, whereas BraC belongs to PTHR47151. Sequence and locus architecture support the analogous receptor role. They do not establish a one-to-one relationship between these binding proteins or the KT2440 ligand spectrum. [Fernández et al., 2019](https://pubmed.ncbi.nlm.nih.gov/31627455/)
