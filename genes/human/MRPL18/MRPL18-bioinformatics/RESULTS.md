# Human uL18m in mitochondrial particles

In 7QI4, author chain P of human uL18m contacts structural tRNA-Val at 32 residue pairs and 16S rRNA at eight residue pairs within 4 Å. Thr86 OG1 approaches G24 OP1 at 2.55 Å. Arg173 NH2 approaches 16S U2882 O4′ at 2.52 Å. The latter is polymer position 1209 in this model. The 6ZM5 model independently resolves both RNA interfaces and places the nearest OXA1L atom 96.46 Å from uL18m. The scripts report author and polymer positions separately in each structure. [Coordinate measurements](structures.tsv) · [Human protein assignments](chains.tsv)

At the aligned position corresponding to human Thr86, 90 of 491 PANTHER 19.0 sequences retain Thr and 375 have Ser. The contact in the human particle establishes the ligand there. Sequence conservation alone leaves the bound RNA in other lineages open. [Alignment](family.tsv)

MitoCarta3.0 assigns the human protein to the matrix with matrix-directed APEX evidence. MitoCoP identifies Q9H0U6 in group 10188. The gene's Reactome events include it through the 39S subunit. The original tear-proteomics Table II names RM18_HUMAN and MRPL18 in the human samples. [MitoCarta3.0](mitocarta.tsv) · [MitoCoP](mitocop.tsv) · [Reactome paths](participants.tsv) · [Tear proteome](tear_table.tsv)

## Plant and bacterial particles

PDBe maps P0C018 to chains CP and DP in the *E. coli* ribosome 4YBB and P82195 to chain Q in the spinach chloroplast ribosome 5MLC. The cauliflower mitochondrial particle 6XYW was modeled with the *Arabidopsis* At5g27820 protein sequence, mapped to Q8LDK5. The deposited RNA names give only their lengths. Global sequence alignment to the three annotated cabbage mitochondrial rRNAs in ENA JF920286.1 identifies chains 3 and 1 as 5S and 26S, respectively. The 5S alignment has 117 identities across 118 paired positions. At 4 Å the protein makes 36 residue–nucleotide contacts with 5S and seven with 26S. These counts apply to the deposited cauliflower particle. [Chain assignments, alignments and contacts](plant_bacterial_particles.tsv)

All 15 representative accessions have the same subfamily in the per-species PANTHER 19.0 classification and the UniProt entry. The tree includes 491 leaves. SF7 includes 44 members, but their common ancestor has 102 descendants. In contrast all 40 descendants of the SF8 common ancestor are assigned SF8. The two Arabidopsis RNA splicing factors therefore provide different levels of evidence about their respective ancestral clades. [Classifications](classifications.tsv) · [Leaf assignments and clade sizes](family.tsv)

## Reproduction

Run these commands from this directory using the repository environment. The structural measurements use model 1, polymer heavy atoms and blank or A alternate conformers. The alignment reads the repository PANTHER 19.0 release database. MitoCarta's legacy workbook requires xlrd.

```bash
out=$(mktemp -d)
for source in chains structures family classifications plant_bacterial_particles external_mappings locations intact participants tear_table
do
    python "$source.py" > "$out/$source.tsv" || exit 1
    diff -u "$source.tsv" "$out/$source.tsv" || exit 1
done
curl -fsSL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o "$out/mitocarta.xls"
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$out/mitocop.xlsx"
python mitocarta.py "$out/mitocarta.xls" | diff -u mitocarta.tsv -
python mitocop.py "$out/mitocop.xlsx" | diff -u mitocop.tsv -
```

## GO compartment relations and tRNA-binding comparators

`python go_context.py > go_context.tsv` queries the direct QuickGO relationships and exact human GO:0000049 annotations. On 26 December 2026, GO placed the mitochondrial large subunit under the mitochondrial ribosome and the mitochondrial ribosome under the matrix by `part_of`. The exact-term queries returned zero rows for MRPL38, MRPL40 and MRPL48. The counts describe current annotations; the observed RNA contacts in MRPL18 are evaluated from the three deposited structures.
