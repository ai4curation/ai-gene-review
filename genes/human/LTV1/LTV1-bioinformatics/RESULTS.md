# Human LTV1 contacts with 18S rRNA and their alignment across PTHR21531

## Contacts in human pre-40S structures

In RRP12-B2 (7WTZ), 31 LTV1 residues make 210 heavy-atom pairs within 4 Å of 18S rRNA. The human RRP12-B2 structure places LTV1 Lys420 NZ 2.34 Å from the OP2 phosphate oxygen of U1045 in 18S rRNA. In RRP12-B3 (7WU0), 26 LTV1 residues make 193 such pairs, with Asn448 ND2 closest to G1849 OP1 at 2.414 Å. The earlier RRP12-A1 particle (7WTU, without CK1) has one pair at this cutoff, between Tyr369 OH and A1712 OP1 at 3.981 Å. The models differ in how much of LTV1 is resolved. Contact counts describe the deposited coordinates, and give no estimate of affinity or of the contribution of an individual residue to binding. [Human pre-40S structures and state assignments](https://pubmed.ncbi.nlm.nih.gov/36321656/)

The calculation uses model 1 of each RCSB mmCIF deposit. Entity descriptions identify the LTV1 and 18S rRNA polymer chains. The program counts all pairs of deposited atoms heavier than hydrogen within a Euclidean distance of 4.0 Å, including the cutoff. Chain and residue identifiers are mmCIF label identifiers. The output records the input SHA-256 digest, chains, contacting residues and nearest atom pair for each state. [Structural measurements](structural-contacts.yaml)

## PANTHER 19.0 alignment

Human Q96GA3 Lys420 maps to alignment column 469 (one-based). Of the 42 human residues in the modeled helix from 427 through 468, 40 map to columns 478–517. Of 110 SF0 proteins, 94 cover at least 30 of the 40 mapped columns in the human 427–468 helix. At the Lys420 column, 24 SF0 sequences have lysine and 23 have arginine. All eight grass SF1 sequences have a gap at the alignment column for human Lys420 and throughout the columns corresponding to the modeled human C-terminal helix. Budding-yeast Ltv1 (P34078, SF0) also has zero occupied helix columns, yet cross-linking detects precursor 18S rRNA binding in yeast. The SF1 gaps alone therefore cannot establish loss of RNA binding. [Alignment measurements for all 118 leaves](helix-coverage.yaml) · [Yeast cross-linking](https://pubmed.ncbi.nlm.nih.gov/20453830/)

The calculation embeds the human alignment row in its full-length sequence using the repository's PANTHER sequence-mapping code. For each leaf it counts non-gap residues at the mapped human helix columns and reads the residue at the separate Lys420 column. Subfamily assignments, alignment rows and full-length sequences come from the same release.

## Reproduction

From the repository root with its Python environment active and the PANTHER 19.0 release available locally, run the following command. The first argument is a reusable coordinate directory. The script downloads any missing mmCIF files from RCSB. The second argument identifies the read-only release database prepared by the repository's `just fetch-panther-release` recipe.

```sh
analysis_dir=genes/human/LTV1/LTV1-bioinformatics
just -f "$analysis_dir/justfile" all /tmp/ltv1-coordinates "$PWD/.cache/panther_release/PANTHER19.0.sqlite"
```

The analysis used Biopython 1.85, SciPy 1.16.1, NumPy 2.3.2 and PyYAML 6.0.2. The generated YAML files record the coordinate checksums and the PANTHER release source URLs.
