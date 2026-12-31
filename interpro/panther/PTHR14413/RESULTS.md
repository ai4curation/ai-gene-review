# bL17 family and organelle assignments

PANTHER 19.0 contains 209 alignment sequences in this family. SF16 spans bacterial, mitochondrial and plastid bL17 proteins. The 19.0 tree assigns five plant sequences to SF22 and two to SF23. All six representative proteins listed in the review agree between the 19.0 species files and UniProt’s PANTHER cross-references. Of the 209 sequences, 197 retain the Asp corresponding to human Asp116 and 21 retain Tyr at the human Tyr62 column. These frequencies apply to the pinned alignment. [PANTHER 19.0](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/)

The potato (M1CNA2) and tomato (A0A3Q7H4H7) leaves carry SF23 in both the 19.0 alignment and the corresponding species files. UniProt currently lists both under SF16. PANTHER 20.0 assigns the tomato sequence to SF25 and does not publish a potato species file. The two Solanum sequences therefore document the 19.0 tree only. [Versioned classifications and UniProt lookups](classification.tsv) · [PANTHER 20.0 species files](https://data.pantherdb.org/ftp/sequence_classifications/20.0/PANTHER_Sequence_Classification_files/)

The 6XYW experiment used a cauliflower mitoribosome. PDB chain An is mapped to the Arabidopsis protein Q8LD39. Yeast 3J6B and trypanosome 6HIX independently identify mitochondrial bL17 chains. Arabidopsis At3g54210 (Q9M385) is a different bL17 paralog. Its gene model occurs in Table S1 row 692 of the chloroplast inventory and Table S2 row 183 of the stroma-enriched inventory. The table extractor reports both original file hashes and worksheet names. [Plant mitochondrial structure](https://pubmed.ncbi.nlm.nih.gov/32251374/) · [Arabidopsis chloroplast proteome](https://pubmed.ncbi.nlm.nih.gov/18431481/)

Run these commands from the repository root with the project Python environment and the release 19.0 PANTHER database. The chloroplast workbooks require xlrd.

```sh
d=interpro/panther/PTHR14413
python "$d/family.py" > "$d/family.tsv"
python "$d/classification.py" > "$d/classification.tsv"
python "$d/particles.py" > "$d/particles.tsv"
python "$d/chloroplast.py" > "$d/chloroplast.tsv"
```
