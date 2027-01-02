# PTHR48249 membership and alignment

The PANTHER 19.0 tree places 119 proteins from 79 species below PTN000310508. One child contains 52 green-plant sequences and the other contains 67 unikont sequences. All experimental seeds of the three PAINT gains resolve within a 66-leaf opisthokont clade. Seven release accessions had no current UniProt primary record in this lookup. Each still covers at least 82% of the aligned human MED13 reference. The domain counts below use only returned primary records.

| Subfamily | Tree leaves | Current records with IPR051139 |
| --- | ---: | ---: |
| SF1 (MED13L) | 20 | 18 |
| SF3 (broad MED13 group) | 76 | 72 |
| SF4 (vertebrate MED13) | 23 | 22 |

Human MED13 has 1,779 occupied alignment columns. MED13L overlaps 1,730 of them and has 58.6% identity across that overlap. The smallest overlap is the fission yeast Med13, with 379 columns. It retains IPR009401, IPR041285 and IPR051139, and has independent biochemical evidence for Mediator membership (PMID:12738880). The two zebrafish accessions A2VCZ5 and E7FCQ8 both fall in SF4 in the release tree and in the current UniProt classifications.

## Reproduction

Run from the repository root with the shared Python environment and the pinned PANTHER 19.0 database under `.cache/panther_release/`.

```bash
just phylo-family PTHR48249
python interpro/panther/PTHR48249/bioinformatics/members.py > members.tsv
```

The first command reads the committed PAINT snapshot and resolves its nodes and experimental seeds on the release tree. The second joins the tree and release alignment by leaf accession, then queries UniProt for current names, classifications and InterPro cross-references. Identity uses columns occupied in both aligned sequences. Coverage uses occupied human MED13 columns as its denominator. The committed table records the responses on 2026-12-28.

## Subfamily clades in PANTHER 19.0

For each subfamily, the most recent common ancestor of its leaves was checked against every leaf below that ancestor in the pinned PTHR48249 tree. PTN002584079 contains precisely the 23 SF4 leaves, and PTN002584073 contains precisely the 20 SF1 leaves. The 76 SF3 leaves have their common ancestor at the family root, PTN000310508, which also contains all 43 SF4 and SF1 leaves. SF3 therefore has no exclusive clade root.
