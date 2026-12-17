# PP_0616 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0616` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0616 is curated as the LivG-like ATP-binding subunit of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. CDD `cd03219`, InterPro `IPR032823`, and FunFam `3.40.50.300:FF:000421` support a BCAA-import ATPase role.
- The existing plasma membrane annotation is retained as peripheral association with the inner-membrane permease pair, not as evidence that PP_0616 is itself an integral membrane protein.

## Localization reassessment

The previous assessment left the plasma membrane row UNDECIDED. The KT2440 UniProt record identifies a LivG-like ATPase and provides no localization measurement or evidence of membrane attachment. The core function describes ATP coupling.

## 2026-12-14 homolog evidence

KT2440 PP_0616 and Pseudomonas aeruginosa PAO1 BraF (P21629) share 109 identical residues across 242 aligned residue pairs. Counts come from a global alignment of the full-length UniProt sequences with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The pairs exclude gaps. [Reviewed BraF annotation](../../PSEAE/braF/braF-ai-review.yaml)

Hoshino and colleagues reconstituted transport with the five P. aeruginosa Bra components. The complex transported leucine, alanine and threonine, and leucine uptake required internal ATP. The KT2440 five-gene locus supports transfer of the subunit roles. Its individual substrate affinities have not been measured. [Reconstitution study](https://pubmed.ncbi.nlm.nih.gov/1400443/)

PAO BraF was recovered in a membrane fraction after heterologous expression. The PAO BraDEFG proteins formed a complex in the E. coli membrane. The KT2440 localization is inferred for a peripheral ATPase associated with the inner-membrane permeases. [Membrane fraction study](https://pubmed.ncbi.nlm.nih.gov/2120183/)

PTHR45772 describes an ATPase component of an ABC transporter for natural amino acids. The motor family supports ATP coupling, while the substrate-binding protein helps determine ligand range. The transporter could accept substrates beyond branched-chain amino acids.

The new BraF evidence supports ACCEPT for plasma membrane and places ATP hydrolysis at the membrane-associated complex.

PP_0616 and PAO1 BraF (P21629) share 109/242 identical aligned residues (45.0%). Their PANTHER placements are PTHR45772:SF3 and PTHR45772:SF11. The sequence comparison supports a subunit-role inference and leaves one-to-one orthology unresolved. [Reproducible comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Sonawane et al. assign BraDEFG to PP1140–PP1137, a separate KT2440 locus. Their expression study does not assign the PAO1 ligand spectrum to PP_0615–PP_0619. [Primary study](https://pubmed.ncbi.nlm.nih.gov/17021207/)

## Two-locus comparison

PP_1138 is the subfamily-matched KT2440 ortholog of PAO1 BraF. The side-by-side alignments supersede the earlier single-locus interpretation. The functional inference for PP_0616 rests on its KT2440 domain and locus. [Sequence comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

The current GO:0005886 judgment is ACCEPT for peripheral association with the cytoplasmic face of the assembled importer. The earlier UNDECIDED entry records an intermediate judgment.
