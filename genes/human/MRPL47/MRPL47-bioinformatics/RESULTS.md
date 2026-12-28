# MRPL47 in mitochondrial large subunits

Human uL29m has 58 residue–nucleotide pairs within 4 Å of the 16S RNA in 7QI4. The independent models 6ZM5 and 3J7Y also resolve the Lys230–G1681 contact. In 6ZM5 six residue pairs place uL29m within 4 Å of OXA1L. The closest pair is the Trp168 backbone O and OXA1L Leu434 CD2, 3.54 Å apart. Glu161 OE2 is 3.75 Å from Lys425 NZ. The RNA author number G1681 corresponds to polymer position 11 in 7QI4; deposited and polymer numbering are reported separately. [Coordinate measurements](structures.tsv) · [Protein identification](chains.tsv)

The large-subunit RNA contacts its uL29m homolog in yeast 3J6B (67 residue pairs), *T. brucei* 6HIX (40 pairs) and cauliflower 6XYW (42 pairs). The plant protein chain was modeled with the Arabidopsis Q94JQ7 sequence. The generic 6XYW RNA chain name was resolved by comparison with cabbage mitochondrial 26S, 18S and 5S sequences from ENA JF920286.1. Protein assignments use SIFTS. Counts use model 1 heavy atoms of polymer residues, blank or A alternate conformations, and a 4 Å cutoff. [Comparative particles](comparative_particles.tsv)

The release alignment places human Glu161 at column 134 (25 Glu, 62 gaps) and Lys230 at column 186 (17 Lys, 80 gaps). The yeast, trypanosome and plant coordinates establish the interface independently of the retention of a specific human residue. Three short plant models cover only portions of longer homologs. [PANTHER 19.0 tree and alignment](family.tsv) · [Short models](short_models.tsv)

Five human models resolve residues 63–110, which are absent from the short splice product. None resolves the residues that distinguish isoforms 1 and 2. Canonical coverage uses SIFTS and deposited residues with a positive observed fraction, with each amino acid checked against the UniProt sequence. ENA CDS translations BC032522.1 and BC021575.1 match isoforms 2 and 3 exactly. [Sequence coverage](isoforms.tsv) · [cDNA translations](clones.tsv)

HPA047779 localized the protein to mitochondria in the profiled human cell lines. MitoCoP reported a group containing both of the longer products. MitoCarta3.0 includes matrix APEX evidence. Thirteen Reactome records contain MRPL47 through the 39S complex. [Human Protein Atlas](locations.tsv) · [MitoCoP](mitocop.tsv) · [MitoCarta](mitocarta.tsv) · [Reactome participants](participants.tsv) · [Original GO mappings](external_mappings.tsv)

## Reproduction

From this directory, use the repository environment with Biopython, SciPy, openpyxl and xlrd. The family analyses use the PANTHER 19.0 release database at the configured repository path. Coordinate reports include the compressed mmCIF SHA-256 digests.

```bash
out=$(mktemp -d)
for source in chains structures comparative_particles family short_models isoforms clones locations participants external_mappings
do
    python "$source.py" > "$out/$source.tsv" || exit 1
    diff -u "$source.tsv" "$out/$source.tsv" || exit 1
done
curl -fsSL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o "$out/mitocarta.xls"
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$out/mitocop.xlsx"
python mitocarta.py "$out/mitocarta.xls" | diff -u mitocarta.tsv -
python mitocop.py "$out/mitocop.xlsx" | diff -u mitocop.tsv -
```
