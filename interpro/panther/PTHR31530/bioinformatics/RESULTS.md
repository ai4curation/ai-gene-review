# MINAR family source records

Run the following commands from the repository root with the project environment. Each script writes its tabular output to standard output.

```bash
d=interpro/panther/PTHR31530/bioinformatics
python "$d/representatives.py" > "$d/representatives.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/location_mappings.py" > "$d/location_mappings.txt"
```

The PANTHER 19.0 tree separates human MINAR1 (SF2) and MINAR2 (SF4). The table reports their rodent and fish relatives, including the two zebrafish SF2 leaves. It preserves a released fish leaf for which UniProt returned no current assignment. The IntAct extract matches publications and accession pairs, including the two isoform-specific HuRI partners. An empty IntAct result describes database coverage; the individual interaction studies are examined directly in the gene reviews. The location file contains the three GO Consortium mappings used by the imported Swiss-Prot location annotations.
