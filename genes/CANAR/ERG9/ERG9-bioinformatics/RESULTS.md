# B8441 Erg9 sequence and PANTHER graft

The input is the 445-residue A0A2H0ZGX1 sequence in the adjacent UniProt record. Run `python hydropathy.py` to calculate the mean Kyte–Doolittle score in 19-residue windows. Only the window at residues 427–445 reaches 2.0 (mean 2.18). The hydrophobic C terminus is consistent with a membrane anchor. The profile offers no support for a conventional multipass sugar carrier. It cannot identify the organelle, membrane orientation or an exact transmembrane segment count.

The PANTHER 19.0 node table identifies PTN002614878 as AN70 in PTHR11626:SF2. The leaf table maps AN70 to A0A1D8PI71, C. albicans Erg9. In the family tree the root-to-leaf path is PTN001700951, PTN000179294, PTN000179295, PTN000179296, PTN000907895, PTN000907896, PTN000179320, PTN000179321, PTN002267375, PTN000907898 and PTN002614878. The published IBD terms on this path include the synthase reaction and FPP metabolism at PTN001700951, ER membrane at PTN000179294 and ergosterol synthesis at PTN000907895. TreeGrafter uses the reference placement as electronic evidence for B8441. [C. albicans Erg9](https://www.uniprot.org/uniprotkb/A0A1D8PI71/entry)

To reproduce the graft lookup, run the following from the repository root with the repository runtime. The script reads the TreeGrafter identifier from the B8441 GOA file and opens the PANTHER 19.0 release database read-only. Supply `--db /path/to/PANTHER19.0.sqlite` if the release is stored outside the default repository cache.

```sh
uv run python genes/CANAR/ERG9/ERG9-bioinformatics/graft_lineage.py
```

In the release archive, `PAINT_Annotations/PAINT_Annotatations_TOTAL.txt` supplies the PTN, AN and subfamily mapping. `Tree_MSF/PTHR11626.tree` supplies the parent–child topology and the leaf accession. The script joins the resulting path to the repository's PAINT table and prints all matching assertions, including their negation flags. The terminal accession is the reference enzyme used for transfer to B8441. [PANTHER 19.0 TreeGrafter archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [Family PAINT table](../../../../interpro/panther/PTHR11626/PTHR11626-paint.tsv)
