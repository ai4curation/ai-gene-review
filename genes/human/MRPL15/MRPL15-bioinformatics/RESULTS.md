# Human mitochondrial uL15m

In the 7QI4 human mitoribosome, uL15m and 16S rRNA have 168 residue–nucleotide pairs within 4 Å. The equivalent counts are 160 in 6ZM5 and 165 in 3J7Y. In 7QI4 and 6ZM5 the closest modeled mRNA atoms are 82.49 Å and 83.27 Å from uL15m. In 6ZM5 the closest OXA1L atom is 41.46 Å away. The table reports model 1 heavy atoms, author chain and residue identifiers, and hashes of the deposited mmCIF files. [Coordinates](structure.tsv) · [Chain assignments](chains.tsv)

RBPbase lists MRPL15 in both the HEK293 and HeLa poly(A) capture experiments. The workbook identifies the protein and the study. It leaves the contacting transcript unresolved. MitoCarta3.0 assigns Q9P015 to the matrix. MitoCoP identifies it as the leading accession of protein group 11121. [RNA capture](rbpbase.tsv) · [Matrix inventory](mitocarta.tsv) · [Protein group](mitocop.tsv)

All 13 Reactome event paths pass through the 39S particle before reaching R-HSA-5368193. The separate IntAct extract reports the assay, interacting accessions and record identifiers for each original human IPI pair. [Event paths](participants.tsv) · [Interaction records](intact.tsv)

The two InterPro entries IPR005749 and IPR030878 each map to structural constituent of ribosome, translation and large ribosomal subunit. The curated UniProt location SL-0173 maps to mitochondrion. The extract preserves all seven source lines. [GO external mappings](external_mappings.tsv)

Arabidopsis leaf RNA interactome capture assigns At3g25920 and At5g64670 to separate protein groups. The former occurs in the quantitative sheet and the latter in the semiquantitative sheet. [Primary workbook extract](plant_capture.tsv) · [PMID:32344669, Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7226388/)

## Reproduction

Run the Python files from this directory. The structure analysis uses Biopython, NumPy, SciPy and requests. Its optional `--coordinate-dir` argument reads locally retained lowercase PDB codes with the suffix `.cif.gz`. The remaining database queries use requests. The workbook readers use openpyxl (assembly, MitoCoP and RBPbase) and xlrd (MitoCarta).

The 19.0 reference tree places the 52-leaf green-plant plastid branch inside the 87-leaf bacterial gain. The two SF14 Brassica entries lie on the separate mitochondrial branch. PDBe records the protein and RNA entity names, chain assignments and author-to-polymer RNA numbering. Sequence comparisons identify the algal paralogs independently of protein names. The coordinate script uses these entity assignments to select the ligands. The source records also give the HPA antibody results per cell line and the extent of the plant protein models. [Tree and alignment](family.tsv) · [PANTHER classification check](classifications.tsv) · [PDBe entities](entities.tsv) · [Expression and plant records](records.tsv)

```bash
outdir=$(mktemp -d)
# Run from this directory. family.py reads the repository PANTHER 19.0 release database.
for analysis in entities structure chains participants intact external_mappings plant_capture records family classifications
do
    python "$analysis.py" > "$outdir/$analysis.tsv" || exit 1
    diff -u "$analysis.tsv" "$outdir/$analysis.tsv" || exit 1
done
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11638073.1/41594_2024_1356_MOESM13_ESM.xlsx' -o "$outdir/assembly.xlsx"
python assembly.py "$outdir/assembly.xlsx" | diff -u assembly.tsv -
curl -fsSL 'https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx' -o "$outdir/rbp.xlsx"
curl -fsSL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o "$outdir/mitocarta.xls"
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$outdir/mitocop.xlsx"
python rbpbase.py "$outdir/rbp.xlsx" | diff -u rbpbase.tsv -
python mitocarta.py "$outdir/mitocarta.xls" | diff -u mitocarta.tsv -
python mitocop.py "$outdir/mitocop.xlsx" | diff -u mitocop.tsv -
```
