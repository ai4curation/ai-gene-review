# PP_0617 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0617` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0617 is curated as the LivM-like inner-membrane permease of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. InterPro `IPR043428`, CDD `cd06581`, and the nine predicted transmembrane helices support a BCAA permease subunit role.
- The generic InterPro rows for `membrane`, `transmembrane transporter activity`, and `transmembrane transport` are true but less precise than the plasma-membrane and BCAA-transport rows.

## 2026-12-14 homolog evidence

KT2440 PP_0617 and Pseudomonas aeruginosa PAO1 BraE (P21628) share 96 identical residues across 318 aligned residue pairs. Counts come from a global alignment of the full-length UniProt sequences with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The pairs exclude gaps. [Reviewed BraE protein](https://www.uniprot.org/uniprotkb/P21628/entry)

Hoshino and colleagues reconstituted transport with the five P. aeruginosa Bra components. The complex transported leucine, alanine and threonine, and leucine uptake required internal ATP. The KT2440 five-gene locus supports transfer of the subunit roles. Its individual substrate affinities have not been measured. [Reconstitution study](https://pubmed.ncbi.nlm.nih.gov/1400443/)

The complete reviewed E. coli location record is stored verbatim in [the gene evidence folder](PP_0617-bioinformatics/P22729-uniprot.txt). The file can be retrieved byte-for-byte from [UniSave entry version 162](https://rest.uniprot.org/unisave/P22729?format=txt&versions=162).

PP_0617 and PAO1 BraE (P21628) share 96/318 identical aligned residues (30.2%). Their PANTHER placements are PTHR30482:SF17 and PTHR30482:SF20. The sequence comparison supports a subunit-role inference and leaves one-to-one orthology unresolved. [Reproducible comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Sonawane et al. assign BraDEFG to PP1140–PP1137, a separate KT2440 locus. Their expression study does not assign the PAO1 ligand spectrum to PP_0615–PP_0619. [Primary study](https://pubmed.ncbi.nlm.nih.gov/17021207/)

## Two-locus comparison

PP_1139 is the subfamily-matched KT2440 ortholog of PAO1 BraE. The side-by-side alignments supersede the earlier single-locus interpretation. The functional inference for PP_0617 rests on its KT2440 domain and locus. [Sequence comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Verify the archived E. coli input with `sha256sum PP_0617-bioinformatics/P22729-uniprot.txt` from this folder. Expected SHA-256 is `62eed1dba589a3db07795e7093a6b2a368767d141ecea8267db84be446df6241`.
