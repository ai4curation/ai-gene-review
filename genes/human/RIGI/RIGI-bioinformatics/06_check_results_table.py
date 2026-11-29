#!/usr/bin/env python
"""Assert that the numbers in RESULTS.md's per-allele table come from the derived TSV.

Written because they once did not: the Arg109 chain-B figures were typed by hand into the
table and did not appear anywhere in results/hel2i_allele_split.tsv. Every numeric cell of
that table is now checked against the file it claims to summarise. Exit code 1 on any
mismatch, so this can be run after editing either side.
"""
import csv, re, sys
from rigi_common import HERE, RES

LABELS = {"Arg109 (CARD2)": "109", "Glu510": "510", "Gln517": "517", "Asp550": "550"}
ROW = re.compile(r"\| (Arg109 \(CARD2\)|Glu510|Gln517|Asp550) \| ([\d.]+) / ([\d.]+)[^|]*\| ([\d.]+) / ([\d.]+) \|")

def main():
    tsv = {(r["position"], r["chain_4A2W"]): r for r in csv.DictReader(open(RES / "hel2i_allele_split.tsv"), delimiter="\t")}
    text = (HERE / "RESULTS.md").read_text()
    seen, bad = 0, 0
    for m in ROW.finditer(text):
        pos = LABELS[m.group(1)]
        a, b = tsv[(pos, "A")], tsv[(pos, "B")]
        expected = (a["min_dist_CARD2_A"], b["min_dist_CARD2_A"],
                    a["min_dist_CARD-helicase_linker_A"], b["min_dist_CARD-helicase_linker_A"])
        got = m.group(2, 3, 4, 5)
        seen += 1
        if got != expected:
            bad += 1
            print(f"MISMATCH {m.group(1)}: RESULTS.md says {got}, hel2i_allele_split.tsv says {expected}")
    if seen != len(LABELS):
        print(f"ERROR: found {seen} table rows, expected {len(LABELS)}")
        return 1
    print(f"{seen} table rows checked against results/hel2i_allele_split.tsv; {bad} mismatched")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
