# Reproducing the MRPS23 evidence

Run these commands from this directory in the repository Python environment. The legacy Excel files need xlrd 2.0 or later. The PANTHER parser reads the pinned 19.0 release used by the repository.

```sh
python structure.py > structure.txt
python family.py > family.txt
python tables.py > tables.tsv
python sources.py > sources.tsv
python participants.py > participants.tsv
python interactions.py > interactions.tsv
```

* **Human structures.** Model 1 heavy atoms in the deposited 3J9M and 7QI4 mmCIFs give 10 and 16 distinct mS23–12S residue pairs at 4 Å. The two Pro40 contacts are to the uS2m Thr233 carbonyl. The 7QI4 mRNA has zero contacts at that cutoff. Distances and mmCIF digests are in [structure.txt](structure.txt). The calculation uses author chain and residue numbering, accepts blank or A alternate conformers and restricts the RNA count to canonical nucleotides. [3J9M](https://www.rcsb.org/structure/3J9M) · [7QI4](https://www.rcsb.org/structure/7QI4)
* **Evolutionary scope.** The 37-leaf alignment retains Pro40 in all reference sequences. Human Arg48 and Arg50 align to columns 50 and 52 and are less conserved. Each release leaf and its subfamily appears in [family.txt](family.txt). The current UniProt records place three of those leaves in a different family. [Database classifications](sources.tsv)
* **Primary workbooks.** The HeLa Table S1 columns report gene, symbol, interactome assignment, crosslink and control calls, and RefSeq. The kidney-cell Table S1 columns report group number, RefSeq, symbol and UniProt accession. Fission yeast Table 6 reports clone, locus and location. Workbook hashes and one-based row numbers are in [tables.tsv](tables.tsv). The script accepts local originals through `--castello`, `--baltz` and `--matsuyama`. [Castello et al.](https://doi.org/10.1016/j.cell.2012.04.031) · [Baltz et al.](https://doi.org/10.1016/j.molcel.2012.05.021) · [Matsuyama et al.](https://doi.org/10.1038/nbt1222)
* **Database mappings.** [sources.tsv](sources.tsv) includes the InterPro2GO and UniProt SubCell mapping lines, HPA main and additional locations and gene-level IF reliability, the MitoCoP Table S1 protein group, PDBe chain assignments and UniProt cross-references. The links used by the extractors are in [sources.py](sources.py).
* **Event participants.** Each Reactome route is checked against the event input or output and the nested physical entities. All eleven routes include R-HSA-5368239 and terminate at its Q9Y3D9 component. [Participant paths](participants.tsv)
* **Human pairwise screens.** The IntAct extract retains positive human pairs for the three human partners and original publications in GOA. The output retains the individual experiment IDs and detection methods. [Experiment records](interactions.tsv)
