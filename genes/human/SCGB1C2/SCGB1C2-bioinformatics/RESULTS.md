# SCGB1C2 and the SCGB1C1 I70R variant

Run `python3 compare_paralogs.py` in this directory. The script reads the tracked P0DMR2 sequence and the reviewed human Q8TD33 sequence and variant feature from UniProt. On 2026-12-27 it returned the following.

```text
Canonical lengths (P0DMR2, Q8TD33): 95, 95.
Canonical difference at 70: Q8TD33 has I, P0DMR2 has R.
Substituting I70R (rs2686894) in Q8TD33 reproduces the complete P0DMR2 sequence.
```

A peptide compatible with P0DMR2 is also compatible with the SCGB1C1 I70R protein. This comparison concerns protein identification by sequence. HuRI used defined ORF constructs in its interaction screen. [UniProt Q8TD33](https://www.uniprot.org/uniprotkb/Q8TD33/entry) [source: PMID:32296183 "We screened this search space a total of nine times with a panel of three Y2H assay versions (Fig. 1a, b)."]
