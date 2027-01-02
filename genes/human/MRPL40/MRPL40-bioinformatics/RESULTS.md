# MRPL40 RNA contacts and PTHR13359 family evidence

PDBe maps Q9NQ50 to author chain 8 in four human mitoribosome deposits. The contact measurements distinguish mRNAs, small-subunit 12S rRNA, translating tRNAs and the structural tRNA occupying the mitochondrial large-subunit central protuberance.

| Structure | RNA | Closest protein and RNA atoms (author numbering) | Distance | Residue pairs within 4 Å |
| --- | --- | --- | ---: | ---: |
| 6ZSG | A-site tRNA | Lys69 NZ and Y5P17 OP1 | 3.22 Å | 3 |
| 6ZSG | P-site tRNA | Lys77 NZ and P5P52 OP1 | 2.57 Å | 9 |
| 3J7Y | Structural mt-tRNA(Val) | Ser78 OG and C1628 O4′ | 2.80 Å | 13 |
| 7QI4 | Structural mt-tRNA(Val) | Ser122 O and C28 O2′ | 2.92 Å | 15 |
| 7QI4 | 12S rRNA | Arg51 NH2 and C1561 OP2 | 2.92 Å | 2 |
| 6ZM5 | 12S rRNA | Arg51 NH2 and C1561 OP2 | 2.84 Å | 2 |
| 7QI4 | mRNA | Ser47 N and G7 OP2 | 2.99 Å | 4 |
| 6ZM5 | mRNA | Ser47 N and C19 OP2 | 2.63 Å | 4 |

The mRNA and 12S rRNA contacts involve different atoms of mL40. In 6ZM5 the nearest mL40 and OXA1L heavy atoms are 112.75 Å apart. The membrane-tethered particle therefore places mL40 in the translation machinery without demonstrating direct binding to OXA1L. [6ZSG](https://www.rcsb.org/structure/6ZSG) · [3J7Y](https://www.rcsb.org/structure/3J7Y) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

In human 3J7Y, author Ser78 maps to UniProt Q9NQ50 Ser122. All table entries use the deposited author numbering. The source mappings are in [chains.tsv](chains.tsv).

## Reproduce the measurements

Run the following from the repository root in the project environment.

```bash
dir=genes/human/MRPL40/MRPL40-bioinformatics
python "$dir/structure.py" > /tmp/mrpl40-structure.tsv
diff -u "$dir/structure.tsv" /tmp/mrpl40-structure.tsv
python "$dir/chains.py" > /tmp/mrpl40-chains.tsv
diff -u "$dir/chains.tsv" /tmp/mrpl40-chains.tsv
```

The calculation uses wwPDB mmCIF model 1, polymer heavy atoms, and unlabelled or A alternate conformers. It reports the closest atom pair and counts the unique author residue pairs with a heavy-atom separation at most 4 Å. SHA-256 digests identify the mmCIF inputs. PDBe supplies polymer names, chains and UniProt mappings, and RCSB supplies the primary citation for each deposit.

## Plant RNA contacts and family scope

The cauliflower 6XYW deposit models mL40 using the Arabidopsis At4g05400 sequence (Q9M0V5, SF2). The RNA deposited as chain 3, entity 44, aligns to mitochondrial 5S rRNA from Brassica oleracea with 117 nucleotide identities, one mismatch and one gap across the full alignment. Arg183 NH2 contacts G57 N3 at 2.23 Å, with 17 residue pairs within 4 Å. The nearest small-subunit rRNA heavy atom is 19.60 Å from mL40 in this particle. This conformation supports a central-protuberance role and limits transfer of the human ligand-specific assignments. The experimental specimen and the reference sequence are identified separately in the deposit. [6XYW](https://www.rcsb.org/structure/6XYW) · [Cauliflower mitoribosome study](https://pubmed.ncbi.nlm.nih.gov/32251374/) · [NC_016118.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_016118.1)

PANTHER 19.0 contains 85 aligned proteins. The most recent common ancestor of the 83 SF2 sequences is the family root, PTN001411073. The two SF3 sequences form the nested clade PTN004418354. The six representative accessions have matching subfamily classifications in the release-19 organism files and UniProt. The plant structure anchors SF2. The particle and the copper-binding activity of the two SF3 paralogs remain undetermined. [Family tree and alignment counts](family.tsv) · [Representative classifications](classifications.tsv)

## Capture assays, localization and database records

Baltz Table S1, “identified proteins” row 153, reports class I MRPL40 in protein group Q9NQ50;C9J419 from human embryonic kidney cells. The row gives a protein-group identification for poly(A) capture. The human coordinates above distinguish contacts with mRNA, 12S rRNA and tRNA. MitoCoP Table S1 identifies group 10670 (Q9NQ50) on both the all-protein and the mitochondrial inventory worksheets. [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Extracted records and workbook hashes](tables.tsv)

The Reactome extraction follows the participants of each curated event to MRPL40. IntAct records identify the exact publication, partner and assay behind each of the seven pairwise GOA rows. The mapping and localization extraction includes the original InterPro2GO and subcellular-location mappings, Human Protein Atlas antibody observations and the PIR S78412 rat peptide comparison. [Reactome participants](participants.tsv) · [IntAct records](intact.tsv) · [Database records](records.tsv)

Run these additional extractions from the repository root with the project environment. The workbook reader also uses xlrd and openpyxl. The family calculation reads the project's PANTHER 19.0 TreeGrafter database. Copy or download the two publisher workbooks to the paths used below. The TSVs include the input workbook and coordinate digests. Live database responses may change after the review date.

```bash
dir=genes/human/MRPL40/MRPL40-bioinformatics
outdir=$(mktemp -d)
for analysis in family classifications plant_rna participants intact records; do
    python "$dir/$analysis.py" > "$outdir/$analysis.tsv" || exit 1
    diff -u "$dir/$analysis.tsv" "$outdir/$analysis.tsv" || exit 1
done
python "$dir/tables.py" --baltz /tmp/baltz.xls --mitocop /tmp/mitocop.xlsx > "$outdir/tables.tsv"
diff -u "$dir/tables.tsv" "$outdir/tables.tsv"
```

The MitoCarta3.0 human inventory assigns MRPL40 to the mitochondrial matrix. The workbook row lists its experimental and computational evidence. To reproduce [mitocarta.tsv](mitocarta.tsv), run the gene-local mitocarta.py with xlrd and the [original human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) as its sole argument. The first output line records the workbook SHA-256 digest.
