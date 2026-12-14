# PP_0615 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0615` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0615 is curated as the LivF-like ATP-binding subunit of the contiguous PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. The assignment rests on the exact UniProt family/domain evidence in `PP_0615-uniprot.txt`, especially `IPR052156` and `cd03224`.
- I did not identify a primary KT2440 uptake or purified ATPase assay for PP_0615; keep the review explicit that the BCAA transport calls are family/locus inferences and subunit contributions to a multi-chain importer.

## 2026-12-14 homolog evidence

KT2440 PP_0615 and Pseudomonas aeruginosa PAO1 BraG (P21630) share 102 identical residues across 229 aligned residue pairs. Counts come from a global alignment of the full-length UniProt sequences with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The pairs exclude gaps. [Reviewed BraG annotation](../../PSEAE/braG/braG-ai-review.yaml)

Hoshino and colleagues reconstituted transport with the five P. aeruginosa Bra components. The complex transported leucine, alanine and threonine, and leucine uptake required internal ATP. The KT2440 five-gene locus supports transfer of the subunit roles. Its individual substrate affinities have not been measured. [Reconstitution study](https://pubmed.ncbi.nlm.nih.gov/1400443/)

PAO BraG was recovered in a membrane fraction after heterologous expression. The PAO BraDEFG proteins formed a complex in the E. coli membrane. The KT2440 localization is inferred for a peripheral ATPase associated with the inner-membrane permeases. [Membrane fraction study](https://pubmed.ncbi.nlm.nih.gov/2120183/)

PP_0615 and PAO1 BraG (P21630) share 102/229 identical aligned residues (44.5%). Their PANTHER placements are PTHR43820:SF2 and PTHR43820:SF4. The sequence comparison supports a subunit-role inference and leaves one-to-one orthology unresolved. [Reproducible comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Sonawane et al. assign BraDEFG to PP1140–PP1137, a separate KT2440 locus. Their expression study does not assign the PAO1 ligand spectrum to PP_0615–PP_0619. [Primary study](https://pubmed.ncbi.nlm.nih.gov/17021207/)

## Two-locus comparison

PP_1137 is the subfamily-matched KT2440 ortholog of PAO1 BraG. The side-by-side alignments supersede the earlier single-locus interpretation. The functional inference for PP_0615 rests on its KT2440 domain and locus. [Sequence comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)
