# bL17 family and organelle assignments

PANTHER 19.0 contains 209 alignment sequences in this family. SF16 spans bacterial, mitochondrial and plastid bL17 proteins. SF22 contains five plant sequences and SF23 contains two. Seven representative memberships were checked against the published species classifications. Of the 209 sequences, 197 retain the Asp corresponding to human Asp116 and 21 retain Tyr at the human Tyr62 column. These frequencies apply to the pinned alignment. [PANTHER 19.0](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/)

The 6XYW experiment used a cauliflower mitoribosome. PDB chain An is mapped to the Arabidopsis protein Q8LD39. Yeast 3J6B and trypanosome 6HIX independently identify mitochondrial bL17 chains. Arabidopsis At3g54210 (Q9M385) is a different bL17 paralog. Its gene model occurs in Table S1 row 692 of the chloroplast inventory and Table S2 row 183 of the stroma-enriched inventory. The table extractor reports both original file hashes and worksheet names. [Plant mitochondrial structure](https://pubmed.ncbi.nlm.nih.gov/32251374/) · [Arabidopsis chloroplast proteome](https://pubmed.ncbi.nlm.nih.gov/18431481/)

Run these commands from the repository root with the project Python environment and the release 19.0 PANTHER database. The chloroplast workbooks require xlrd.

```sh
d=interpro/panther/PTHR14413
python "$d/family.py" > "$d/family.tsv"
python "$d/classification.py" > "$d/classification.tsv"
python "$d/particles.py" > "$d/particles.tsv"
python "$d/chloroplast.py" > "$d/chloroplast.tsv"
```
