# PTHR46007 tree, alignment and source records

The PANTHER 19.0 tree contains 127 leaves from 49 species. Its three native Mediator gains are at PTN008702713. All four membership seeds, all three coactivator seeds and both positive-regulation seeds resolve below the same opisthokont node, PTN005270595. Moving each gain there preserves every seed and removes 42 recipients outside that node. Of the 85 leaves at the destination, six belong to the Caenorhabditis SF9 node PTN008702730. The release tree places this node below PTN005270595 on the path from AN2 to AN107. Once PAINT moves the Mediator membership gain, an ADD_IRD at PTN008702730 would exclude those six leaves and preserve the separate SF7 DPY-22 branch. The move is the current structured request because the PAINT exporter flags a simultaneous move and loss on the same source row as conflicting. SF8 still needs individual decisions because it contains both experimentally supported yeast Srb8 and proteins with unrelated domains.

| Pinned subfamily | Leaves | Current accessions reporting IPR019035 |
| --- | ---: | ---: |
| SF2 | 14 | 12 |
| SF3 | 14 | 13 |
| SF7 | 2 | 2 |
| SF8 | 51 | 6 |
| SF9 | 6 | 0 |
| SF11 | 19 | 13 |
| SF12 | 21 | 0 |

The third column counts positive reports. It includes no imputed signatures for accessions missing from the current UniProt response. SF8 contains yeast Srb8 (P25648), which now has the PANTHER cross-reference PTHR46567:SF1. SF8 also contains an algal acetyltransferase-domain protein and an insect PCM1-domain protein. The six SF9 proteins occupy PTN008702730 and the 21 SF12 proteins occupy PTN008702765. Of the five other PAINT rows returned by the family fetch, two map to PTHR23138 and three to PTHR22902 in the pinned trees. The node assessments cover the three gains that belong to PTHR46007.

The release alignment contains 1,147 non-gap positions for human MED12. Human MED12L overlaps 1,090 of these, with 62.2% identity on the overlap. Coverage is relative to the aligned MED12 row. Full-length human MED12 contains 2,177 residues. Sequence overlap by itself cannot assign an interaction partner or the sign of transcriptional regulation.

## Reproduction

Run these commands from the repository root with the project environment and the pinned PANTHER 19.0 database available at `.cache/panther_release/PANTHER19.0.sqlite`. The other inputs are the committed GOA records and public UniProt, HPA, GO, Reactome and IntAct services. The TSVs record the values returned on 2026-12-28.

```bash
family_dir=interpro/panther/PTHR46007
python "$family_dir/bioinformatics/family.py" > family.tsv
python "$family_dir/bioinformatics/nodes.py" > nodes.tsv
python "$family_dir/bioinformatics/sources.py" > sources.tsv
python "$family_dir/bioinformatics/interactions.py" > interactions.tsv
```

`family.tsv` joins tree leaves to the alignment and current UniProt domains by accession. `nodes.tsv` resolves PAINT node ownership and counts descendant leaves. `sources.tsv` records mapping lines, gene-level HPA reliability, individual antibody observations, donor cross-references and Reactome reference entities. `interactions.tsv` matches target, partner and PMID to non-negated IntAct records. The assay, host, isoform, feature range and expansion columns preserve distinctions between a binary experiment and members of an isolated complex. An empty match records the limits of that lookup.
