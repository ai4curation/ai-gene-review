# Human and bovine mL49 in the OXA1L experiment

Haque et al. used a recombinant human OXA1L tail with bovine ribosomal subunits. Two of the four mL49 peptides in Table 1 distinguish the human and bovine canonical sequences. The other two regions have identical sequences. The UniProt extract below compares the sequence intervals independently of the experiment. PDBe assigns the human accession Q13405 to chain g of 3J7Y and 3J9M. [PMID:20601428, Materials and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/#T1) · [UniProt and PDBe records](orthologs.tsv)

MitoCarta assigns Q13405 to the matrix at row 243, with matrix-directed APEX evidence. The MitoCoP group includes four protein identifiers and has an ambiguous extraction profile. Four accepted large-subunit assignments entail the matrix through the mitochondrial ribosome. [Workbook rows and hashes](inventories.tsv) · [QuickGO relationships](matrix_location.tsv)

Run the following commands from the repository root with requests, xlrd and openpyxl. They read the [MitoCarta human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL49/MRPL49-bioinformatics
python "$d/orthologs.py" > "$d/orthologs.tsv"
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```

## Particle interfaces and evidence sources

At a 4 Å heavy-atom cutoff, mL49 contacts large-subunit rRNA in two human structures, budding yeast and Neurospora. There are 36 and 35 distinct protein-residue/RNA-nucleotide pairs in human 7QI4 and 6ZM5, 56 in yeast 3J6B and 37 in Neurospora 6YWE. The output pairs the author chain and residue number with the polymer sequence position. In the human structures Arg88 and His92 are more than 5 Å from RNA. Asn93 and Tyr97 are within 3.1 Å. These are wild-type structures. [Measurements and coordinate hashes](structure.tsv) · [PDBe molecule and accession assignments](sources.tsv)

The interaction table gives the source accession, isoform, experiment and method for each screen pair. The Reactome table traces Q13405 to each of the 13 annotated reactions through the ribosomal complexes. The family table records each release leaf, node and selected alignment column. [Interaction records](interactions.tsv) · [Reactome participants](participants.tsv) · [Family counts](../../../../interpro/panther/PTHR13477/family.tsv)

Run the following from the repository root with the project Python environment, Biopython, NumPy, SciPy, requests and Beautiful Soup. The PANTHER program reads the pinned 19.0 release database at `.cache/panther_release/PANTHER19.0.sqlite`.

```sh
d=genes/human/MRPL49/MRPL49-bioinformatics
for name in sources structure interactions participants; do
    python "$d/$name.py" > "$d/$name.tsv"
done
f=interpro/panther/PTHR13477
python "$f/family.py" > "$f/family.tsv"
```
