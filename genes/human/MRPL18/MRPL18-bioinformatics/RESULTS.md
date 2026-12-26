# Human uL18m in mitochondrial particles

In 7QI4, author chain P of human uL18m contacts structural tRNA-Val at 32 residue pairs and 16S rRNA at eight residue pairs within 4 Å. Thr86 OG1 approaches G24 OP1 at 2.55 Å. Arg173 NH2 approaches 16S U2882 O4′ at 2.52 Å. The latter is polymer position 1209 in this model. The 6ZM5 model independently resolves both RNA interfaces and places the nearest OXA1L atom 96.46 Å from uL18m. The scripts report author and polymer positions separately in each structure. [Coordinate measurements](structures.tsv) · [Human protein assignments](chains.tsv)

At the aligned position corresponding to human Thr86, 90 of 491 PANTHER 19.0 sequences retain Thr and 375 have Ser. The contact in the human particle establishes the ligand there. Sequence conservation alone leaves the bound RNA in other lineages open. [Alignment](family.tsv)

MitoCarta3.0 assigns the human protein to the matrix with matrix-directed APEX evidence. MitoCoP identifies Q9H0U6 in group 10188. The gene's Reactome events include it through the 39S subunit. The original tear-proteomics Table II names RM18_HUMAN and MRPL18 in the human samples. [MitoCarta3.0](mitocarta.tsv) · [MitoCoP](mitocop.tsv) · [Reactome paths](participants.tsv) · [Tear proteome](tear_table.tsv)

## Reproduction

Run these commands from this directory using the repository environment. The structural measurements use model 1, polymer heavy atoms and blank or A alternate conformers. The alignment reads the repository PANTHER 19.0 release database. MitoCarta's legacy workbook requires xlrd.

```bash
out=$(mktemp -d)
for source in chains structures family external_mappings locations intact participants tear_table
do
    python "$source.py" > "$out/$source.tsv" || exit 1
    diff -u "$source.tsv" "$out/$source.tsv" || exit 1
done
curl -fsSL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o "$out/mitocarta.xls"
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$out/mitocop.xlsx"
python mitocarta.py "$out/mitocarta.xls" | diff -u mitocarta.tsv -
python mitocop.py "$out/mitocop.xlsx" | diff -u mitocop.tsv -
```
