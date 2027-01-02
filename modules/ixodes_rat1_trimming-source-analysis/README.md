# Which tick XRN processes the LSU precursor?

Run from the repository root with the PANTHER 19 release SQLite database available.

```sh
uv run python modules/ixodes_rat1_trimming-source-analysis/compare.py > modules/ixodes_rat1_trimming-source-analysis/comparisons.tsv
```

The UniProtKB 2026_04 query `organism_id:6945 AND xref:panther-PTHR12341` returned two records. Each current sequence was globally aligned against both archived IXOSC leaves with Biopython, BLOSUM62, gap open −10 and extension −0.5. The table gives the uniquely highest-scoring leaf and counts identical and paired residues. Each comparator accession was located separately in the family tree before looking up the shared ancestor.

A0ACM8F5L3 (Rat1) has 716 identities over 756 paired residues with the shorter archived B7QH01 sequence. Its ancestors with yeast Rat1 and mouse Xrn2 are speciation nodes. A0ACM8DUA6 (LOC8031327) groups with yeast Xrn1, and its common ancestor with either experimentally characterized Rat1/Xrn2 comparator is a duplication. Thus the shared exonuclease activity alone cannot assign the ribosomal substrate.

A QuickGO search for A0ACM8F5L3 on 2027-01-02 returned nine electronic annotations, including 5′–3′ RNA exonuclease activity and nucleus. None specified 28S maturation. The tick assignment is inferred from the tree, the mouse knockdown and the yeast reaction. The mouse 28.5S precursor and the yeast 25S′ product are species-specific observations.

A Europe PMC title/abstract search on 2027-01-02 returned zero records for the following query. The control `TITLE_ABS:"Ixodes scapularis" AND TITLE_ABS:HSP70` returned ten records. This search does not exclude experiments described only in full text.

```text
TITLE_ABS:"Ixodes scapularis" AND (TITLE_ABS:XRN2 OR TITLE_ABS:Rat1 OR TITLE_ABS:"28S rRNA maturation" OR TITLE_ABS:"28S pre-rRNA")
```
