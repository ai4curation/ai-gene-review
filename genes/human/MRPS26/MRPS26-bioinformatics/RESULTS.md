# Evidence for human mS26 and its animal homologs

Four human depositions map chain AU to Q9BYN8. The first observed residue is Arg27 in each particle. Arg27 NH2 is 2.74 Å and 2.81 Å from the A700 phosphate in 3J9M and 7QI4. Bovine 3JD5 maps chain d to Q3SZ86. [Chain assignments and publication identifiers](chains.tsv) · [Coordinate measurements](structure.txt)

Baltz et al. Table S1, row 426, identifies MRPS26 (Q9BYN8, NP_110438) in the HEK293 capture experiment. [Primary workbook extract](baltz.tsv) · [PMID:22681889 Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) In the three structures containing mRNA, directly measured distances from mS26 to the modeled transcript exceed 36 Å. [Capture record](capture.tsv) · [Distances and coordinate hashes](structure.txt)

MitoCoP group 10025 contains only Q9BYN8. MitoCarta3.0 assigns this accession to the matrix and lists matrix-directed APEX among its inputs. Eleven Reactome events include the protein via the small subunit. [Location records](locations.tsv) · [Participant paths](participants.tsv) · [Original ontology mappings](mappings.tsv)

Arg27 is retained in 28 of the 30 PANTHER 19.0 sequences. The horse release model carries a gap at this position. Two protein models of the same horse gene retain the N-terminal RKTRHDPP sequence. [Alignment and residue counts](family.tsv) · [Genomic and sequence records](records.tsv)

## Reproduction

Run from the repository root in the project environment. The coordinate calculation uses model 1, the primary conformation, author numbering and heavy atoms. It measures atom-to-atom distances and counts distinct residue pairs within 4 Å. PDBe supplies UniProt chain mappings and observed author residue ranges. RCSB supplies the primary citation for each deposition.

```sh
b=genes/human/MRPS26/MRPS26-bioinformatics
python "$b/chains.py" > "$b/chains.tsv"
python "$b/structure.py" > "$b/structure.txt"
python "$b/capture.py" > "$b/capture.tsv"
curl -fL 'https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1' -o baltz-s1.xls
python "$b/capture.py" --baltz-workbook baltz-s1.xls > "$b/baltz.tsv"
python "$b/participants.py" > "$b/participants.tsv"
python "$b/mappings.py" > "$b/mappings.tsv"
python "$b/records.py" > "$b/records.tsv"
python "$b/family.py" > "$b/family.tsv"
python "$b/locations.py" --mitocop mmc2.xlsx --mitocarta human.mitocarta3.0.xls > "$b/locations.tsv"
```

The workbook readers use openpyxl and xlrd. The source hashes are in the output files. [RBPbase human workbook](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Human MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls)
