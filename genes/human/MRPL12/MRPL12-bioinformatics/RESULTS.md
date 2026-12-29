# MRPL12 and the bL12 stalk

In two human mitoribosome structures, six N-terminal bL12m chains each contact the MRPL10 scaffold. In the human 7O9K assembly intermediate the C-terminal domain of one bL12m copy contacts the G-domain of TUFM. These observations distinguish the two physical interfaces. The RNA-capture experiment that underlies the ancestral mRNA-binding annotation resolves a single Arabidopsis protein group.

## Coordinates and residue numbering

| Deposition | Measured pair | Nearest heavy atoms | Distance |
| --- | --- | --- | ---: |
| 7QI4 | bL12m and MRPL10 | t Leu48 O, I Asn142 ND2 | 2.64 Å |
| 6ZM5 | bL12m and MRPL10 | t1 Leu48 O, I Asn142 ND2 | 2.38 Å |
| 7O9K | bL12m and TUFM | FF Asn157 OD1, t Pro157 O | 2.95 Å |
| 7O9K | bL12m Ala181 and TUFM | FF Ala181 N, t Glu394 OE2 | 22.09 Å |

TUFM author Pro157 maps to UniProt P49411 Pro160. Eight distinct pairs of residues have heavy atoms within 4 Å at the 7O9K interface. The oxygen–oxygen distance establishes proximity. The 7QI4 and 6ZM5 models resolve different lengths of the N-terminal region in each copy. None of the six resolved segments contacts the modeled mRNA or 16S rRNA at 4 Å in either model. These structures leave the potential RNA contacts of the mobile C-terminal domains open. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5) · [7O9K](https://www.rcsb.org/structure/7O9K)

## Family and source records

The PANTHER 19.0 tree covers 375 leaves in 14 subfamilies. The two PAINT plant donors meet at PTN005269405 and are reported together in Table S1, rows 461 and 167 of the combined and semiquantitative sheets. These are two reports of one protein group. Of the 375 alignment rows, 326 have alanine at human Ala181 (column 171), 32 have glycine and ten have a gap. Only 37 have asparagine at the human Asn157 column. The bacterial and organellar stalks share a structural role despite variation at this human interaction surface. [Plant Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7226388.1/biomolecules-10-00661-s001.zip) · [PANTHER family](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR45987)

The human MitoCoP workbook assigns P52815 to group 5029. RBPbase identifies MRPL12 by its Ensembl gene ID in row 23318. The HEK293 and HeLa RIC columns report “no” and the R-Deep column reports “YES”. The latter measures RNA dependence and does not identify a specific RNA ligand. The Reactome paths reach P52815 in thirteen membrane-associated particle events and two matrix substrate events. The IntAct table retains partner isoforms and experimental record identifiers. [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Human RBPbase workbook](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx)

## Reproduction

From the repository root in the project environment, run these commands with the review's release-19 PANTHER tree and alignment cache available. Each script writes tab-separated records to standard output. Workbook and coordinate digests identify the source versions. The live UniProt, Reactome and IntAct records can change.

```bash
dir=genes/human/MRPL12/MRPL12-bioinformatics
for source in chains structure plant_capture rbpbase participants intact classifications records family; do
    python "$dir/$source.py" > "/tmp/mrpl12-$source.tsv"
    diff -u "$dir/$source.tsv" "/tmp/mrpl12-$source.tsv"
done
curl --fail --location https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx -o /tmp/mrpl12-mitocop.xlsx
python "$dir/mitocop.py" /tmp/mrpl12-mitocop.xlsx > /tmp/mrpl12-mitocop.tsv
diff -u "$dir/mitocop.tsv" /tmp/mrpl12-mitocop.tsv
```

The structural calculation uses model 1 polymer heavy atoms, author numbering, and the primary or unlabelled alternate conformation. The PDBe residue mappings distinguish author and UniProt numbering. The family script maps the human residue positions through the PANTHER reference alignment. The classifications script compares 25 representative accessions against the original organism classification files and present UniProt cross-references. The records script retrieves the two matching ARBA condition sets, InterPro2GO and subcellular-location mappings, HPA location, and representative protein signatures.
