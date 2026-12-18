# PP_0618 notes

## 2026-12-13

- `just fetch-gene PSEPK PP_0618` seeded the local GOA and UniProt files; no pre-existing review was present on `main`.
- Deep-research generation was unavailable in this runtime: the installed provider list exposed only `claude_code`, and that path failed because `agentapi` was not on `PATH`. No provider research file was edited or created.
- PP_0618 is curated as the LivH-like inner-membrane permease of the PP_0615-PP_0619 predicted branched-chain amino acid ABC importer. InterPro `IPR052157`, PANTHER `PTHR11795`, and seven predicted transmembrane helices support a BCAA permease subunit role.
- GOA stopped at generic transmembrane transporter/activity rows; the LivH-family evidence supports new branched-chain amino acid transport annotations for this permease.

## 2026-12-14 homolog evidence

KT2440 PP_0618 and Pseudomonas aeruginosa PAO1 BraD (P21627) share 94 identical residues across 283 aligned residue pairs. Counts come from a global alignment of the full-length UniProt sequences with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The pairs exclude gaps. [Reviewed BraD annotation](../../PSEAE/braD/braD-ai-review.yaml)

Hoshino and colleagues reconstituted transport with the five P. aeruginosa Bra components. The complex transported leucine, alanine and threonine, and leucine uptake required internal ATP. The KT2440 five-gene locus supports transfer of the subunit roles. Its individual substrate affinities have not been measured. [Reconstitution study](https://pubmed.ncbi.nlm.nih.gov/1400443/)

The complete reviewed E. coli location record is stored verbatim in [the gene evidence folder](PP_0618-bioinformatics/P0AEX7-uniprot.txt). The file can be retrieved byte-for-byte from [UniSave entry version 132](https://rest.uniprot.org/unisave/P0AEX7?format=txt&versions=132).

TreeGrafter node PTN001248729 lists GO:0005886, GO:0022857 and GO:0055085. The PANTHER 19.0 PAINT release of 2026-08-28 assigns these terms to PTHR11795:AN52. Its row in the release table reads

```text
PTHR11795:AN52	PTHR11795:SF442  GO:0005886;GO:0022857;GO:0055085;  PC00046;	PTN001248729
```

[TreeGrafter annotation table, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

PP_0618 and PAO1 BraD (P21627) share 94/283 identical aligned residues (33.2%). Their PANTHER placements are PTHR11795:SF442 and PTHR11795:SF371. The sequence comparison supports a subunit-role inference and leaves one-to-one orthology unresolved. [Reproducible comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Sonawane et al. assign BraDEFG to PP1140–PP1137, a separate KT2440 locus. Their expression study does not assign the PAO1 ligand spectrum to PP_0615–PP_0619. [Primary study](https://pubmed.ncbi.nlm.nih.gov/17021207/)

## Two-locus comparison

PP_1140 is the subfamily-matched KT2440 ortholog of PAO1 BraD. The side-by-side alignments supersede the earlier single-locus interpretation. The functional inference for PP_0618 rests on its KT2440 domain and locus. [Sequence comparison](../PP_0615/PP_0615-bioinformatics/RESULTS.md)

Verify the archived E. coli input with `sha256sum PP_0618-bioinformatics/P0AEX7-uniprot.txt` from this folder. Expected SHA-256 is `42d0274ceadbbdf3ab648ea5b317d7c4fc0e95772e87be6994431f6571fbde3b`.
