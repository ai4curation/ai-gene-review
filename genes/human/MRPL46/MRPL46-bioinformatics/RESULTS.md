# mL46 at the mitochondrial ribosomal central protuberance

In the human 7QI4 model, the tRNA A76 O3′ and the valine carbonyl carbon lie 1.323 Å apart. mL46 Gln175 NE2 approaches A76 N1 at 3.03 Å. Phe165 and Phe215 each contact A76, and Pro218 approaches the attached valine oxygen at 2.85 Å. Gln219 approaches the C74 phosphate at 2.84 Å. The article identifies the same acceptor-end pocket. [Human cryo-EM study](https://pubmed.ncbi.nlm.nih.gov/38769321/) · [Atom pairs](structure.tsv)

| Deposit | Species and ligand | Closest heavy atoms | Distance | Residue pairs within 4 Å |
| --- | --- | --- | ---: | ---: |
| 3J7Y | Human, structural tRNA-Val | mL46 Phe171 CZ to C1667 OP1 | 3.12 Å | 2 |
| 6ZM5 | Human, structural tRNA-Val | mL46 Lys216 O to C1672 O2′ | 2.50 Å | 11 |
| 7QI4 | Human, structural tRNA-Val | mL46 Gln219 NE2 to C74 OP1 | 2.84 Å | 15 |
| 6XYW | Cauliflower, mitochondrial 5S rRNA | mL46 Trp57 NE1 to U37 O3′ | 2.68 Å | 5 |
| 3J6B | Yeast, mitochondrial 21S rRNA | mL46 Lys89 O to U2419 O2′ | 2.87 Å | 34 |

Positions in the table use author numbering. In 3J7Y, Phe171 maps to human Q9H2W6 Phe215. The cauliflower structure models chain AI with Arabidopsis Q8L7U3. The 118-nt RNA chain 3 aligns to the Brassica oleracea mitochondrial 5S gene (NC_016118.1) with 117 identities, one mismatch and one gap. [Chain assignments](chains.tsv) · [5S alignment](plant_rna.tsv)

Human mL46 Asp110 contacts mS29 Lys189 at 2.98 Å. The GDP modeled on mS29 lies 2.84 Å from mS29 and 12.05 Å from mL46. In the membrane-tethered 6ZM5 complex the shortest distance from mL46 to OXA1L is 137.26 Å. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

## Reproduce

Run from the repository root with the project Python environment. The scripts use Biopython, NumPy, SciPy and requests. PDBe provides chain assignments and author numbering, RCSB provides primary citations and RefSeq provides the plant mitochondrial sequence. The coordinate script reports the compressed wwPDB file digest. It uses model 1 heavy atoms, unlabelled or A alternate conformers, and the two specified non-polymer ligands in 7QI4. Each contact count is the number of unique residue pairs with any heavy atoms within 4 Å.

```bash
dir=genes/human/MRPL46/MRPL46-bioinformatics
outdir=$(mktemp -d)
for analysis in structure chains plant_rna; do
    python "$dir/$analysis.py" > "$outdir/$analysis.tsv" || exit 1
    diff -u "$dir/$analysis.tsv" "$outdir/$analysis.tsv" || exit 1
done
```

## Family classification and localization records

The 115 PANTHER 19.0 leaves fall into SF12 (109) and three two-leaf plant groups. SF12 reaches both sides of the family root, PTN000319538. The most recent common ancestors of SF13, SF16 and SF17 are PTN007604092, PTN009005942 and PTN007604086. The current UniProt subfamily agrees with the release classification for nine of ten checked proteins. The tenth, tobacco A0A1S4C0C6, is in SF16 in the pinned release. UniProt lists that accession as deleted when the protein left the reference proteome. The pepper representative A0A2G2ZVY9 remains classified in SF16 by both sources. [Release tree and alignment](family.tsv) · [Organism classification files and UniProt](classifications.tsv)

MitoCoP Table S1 reports MRPL46 in protein group 10263. The all-protein sheet lists four accessions and designates Q9H2W6 as the majority accession. The mitochondrial inventory identifies Q9H2W6 as the representative. Two Human Protein Atlas antibodies label mitochondria across multiple cell lines. The atlas assigns its immunofluorescence reliability score at the gene level. Each Reactome event traces through its 39S participant to R-HSA-5368247, the human MRPL46 protein. [Original MitoCoP workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Workbook rows](mitocop.tsv) · [Atlas and annotation mappings](records.tsv) · [Reactome event paths](participants.tsv)

The donor identifiers were checked directly. SGD S000005196 maps to P36528, the yeast mL46 chain in 3J6B. The Q57X87 record carries the T. brucei locus Tb927.7.4710. Table I in the original proteomics study identifies this locus on the MRPL46 row and marks its detection in the affinity-purified complex. [UniProt cross-references](records.tsv) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/18364347/)

Run the following from the repository root in the project Python environment. The family script uses the repository’s PANTHER 19.0 tree and alignment database. The workbook reader uses openpyxl. The workbook digest is the first line of mitocop.tsv. The database queries access the live versions of UniProt, the GO external mappings, the Human Protein Atlas and Reactome.

```bash
dir=genes/human/MRPL46/MRPL46-bioinformatics
outdir=$(mktemp -d)
for analysis in family classifications participants records; do
    python "$dir/$analysis.py" > "$outdir/$analysis.tsv" || exit 1
    diff -u "$dir/$analysis.tsv" "$outdir/$analysis.tsv" || exit 1
done
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$outdir/mmc2.xlsx"
python "$dir/mitocop.py" "$outdir/mmc2.xlsx" > "$outdir/mitocop.tsv"
diff -u "$dir/mitocop.tsv" "$outdir/mitocop.tsv"
```

The MitoCarta3.0 human inventory assigns MRPL46 to the mitochondrial matrix. The workbook row lists its experimental and computational evidence. To reproduce [mitocarta.tsv](mitocarta.tsv), run the gene-local mitocarta.py with xlrd and the [original human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) as its sole argument. The first output line records the workbook SHA-256 digest.
