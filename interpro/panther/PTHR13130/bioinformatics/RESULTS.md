# MED27 source checks

Run these commands from the repository root with the project Python environment and the pinned PANTHER 19.0 SQLite release available.

```sh
dir=interpro/panther/PTHR13130/bioinformatics
python "$dir/representatives.py" > "$dir/representatives.tsv"
python "$dir/interactions.py" > "$dir/interactions.tsv"
python "$dir/sources.py" > "$dir/sources.tsv"
```

The representative table compares PANTHER 19.0 tree leaves with current UniProt classifications. Human, mouse, fly and Arabidopsis representatives are in SF4. Both Brassica species represented in SF5 also have an SF4 copy. The two SF5 proteins retain IPR021627 and have lengths comparable to Arabidopsis MED27. These features support complex membership; neither establishes the transcriptional activity of each duplicate.

The interaction table matches human MED27, the submitted partner and the publication in IntAct. The target and partner taxa distinguish assays of two human proteins from experiments using a mouse partner. The expansion column identifies cases where the database represents a purification as a set of bait–prey pairs.

The source table distinguishes an antibody observation, an event compartment, and a vocabulary mapping. HPA007002 was used in all three human cell lines. The HPA reliability value applies to the gene's immunofluorescence data. Each Reactome compartment applies to the event.
