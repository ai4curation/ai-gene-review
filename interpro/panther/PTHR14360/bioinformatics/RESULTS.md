# Evidence for PTHR14360

Run the commands at the repository root with the project Python environment. For the inventory lookup, pass the original MitoCoP supplementary workbook as the argument. [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=interpro/panther/PTHR14360/bioinformatics
python "$d/family.py" > "$d/family.tsv"
python "$d/plant.py" > "$d/plant.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/inventories.py" /path/to/mmc2.xlsx > "$d/inventories.tsv"
for gene in MCUR1 CCDC90B; do
  python "$d/intact.py" "$gene" > "genes/human/$gene/$gene-intact-records.tsv"
done
```

| Source | Result |
| --- | --- |
| PANTHER 19.0 tree and alignment | SF11 includes human MCUR1, the mouse donor and the zebrafish ortholog. Human CCDC90B is in SF14, outside PTN002682949. The two short SF13 ape sequences each match 72 of 83 positions in the human CCDC90B head and zero of 23 in its terminal helix. The table reports residue-pair coverage separately. |
| MitoCarta3.0 and MitoCoP Table S1 | Both human proteins have a MitoCarta inner-membrane assignment and matrix-directed proximity-labeling evidence. MitoCoP classifies MCUR1 group 8995 as integral. CCDC90B group 10126 has zero valid carbonate ratios. |
| Human Protein Atlas, PDBe and transfer records | Two antibodies independently identify mitochondria for CCDC90B. The three chains of 6H9M each include CCDC90B residues 43–126 and a GCN4 fragment. The mouse UniProt record connects Q9CXD6 to its Ensembl protein and MGI locus. |
| IntAct | The gene tables retain positive observations matched to the original publication and both human partner accessions, with method, interaction accession and complex-expansion status. |
| SUBA5 | The experimental MS/MS lists identify Arabidopsis Q9SIV6 and Q94F04 in mitochondrial preparations. Q9SIV6 also occurs in other compartment preparations. |
