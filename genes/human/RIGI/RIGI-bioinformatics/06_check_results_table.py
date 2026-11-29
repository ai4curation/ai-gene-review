#!/usr/bin/env python
"""Assert that the figures RESULTS.md quotes come from the derived TSVs.

Written because two of them once did not: the Arg109 chain-B cells were typed by hand into
the per-allele table and appear in no derived output. The first version of this script
checked only the CARD2 and linker columns while its docstring claimed to check every
numeric cell, which was the same kind of overclaim. It now covers, for the per-allele table
in section 4:

  * the CARD2 and CARD-helicase-linker minima, both crystal copies  (hel2i_allele_split.tsv)
  * the RNA median and range                                        (hel2i_allele_split.tsv)
  * the Arg109 anchor pair counts and minima, both copies           (duck_card_anchor_ranking.tsv)

and, outside the table, the same four anchor figures where the divergence paragraph restates
them. Comparison is numeric, not textual, so that 2.4 in a TSV matches 2.40 in the prose.

What it still does not check: the free prose of the reading column, and the numbers in
sections 1, 2, 3 and 5. Exit code 1 on any mismatch, and also if a block it expects to find
has stopped matching, so that reformatting cannot silently turn the check into a no-op: every
block is protected, and the total number of checks performed is asserted against EXPECTED.
Coverage is asserted in both directions -- a row that stops matching is caught by the per-block
guards, and a row *added* to the table is caught by counting its body rows generically and
requiring that count to equal the number of labels this script knows how to check.

Runs under a bare interpreter: `python3 06_check_results_table.py` from this folder, with
nothing installed.
"""
import csv, pathlib, re, sys

# Deliberately not importing rigi_common: that pulls in requests and Bio.PDB to supply two
# paths, and this check should run under a bare interpreter for a reviewer without the
# project environment. It reads only the two derived TSVs and RESULTS.md.
HERE = pathlib.Path(__file__).resolve().parent
RES = HERE / "results"

LABELS = {"Arg109 (CARD2)": "109", "Glu510": "510", "Gln517": "517", "Asp550": "550"}
# | <label> | <card2 A> / <card2 B> ... | <linker A> / <linker B> | <rna> | <reading> |
ROW = re.compile(
    r"\| (Arg109 \(CARD2\)|Glu510|Gln517|Asp550) \| ([\d.]+) / ([\d.]+)[^|]*\| ([\d.]+) / ([\d.]+) \| ([^|]+)\| ([^|]+)\|")
RNA = re.compile(r"([\d.]+) \(([\d.]+)-([\d.]+)\)")
ANCHOR_IN_TABLE = re.compile(
    r"([\d]+) atom pairs within 4\.5 A of Hel2i at ([\d.]+) A in chain A and ([\d]+) at ([\d.]+) A in chain B")
ANCHOR_IN_PROSE = re.compile(r"([\d]+) atom pairs at ([\d.]+) A here against [\d]+ at ([\d.]+) A there")
# The per-allele table, matched by its own header so that the section 3 variant-placement table
# is not counted too. Group 1 is the body: every line from the |---| separator to the first
# non-pipe line. Counting these generically is what catches a row ADDED to the table, which the
# label alternation in ROW and the fixed EXPECTED between them cannot see.
ALLELE_TABLE = re.compile(
    r"^\| Position \| min to CARD2[^\n]*\n\|[-| ]+\|\n((?:\|[^\n]*\n)+)", re.MULTILINE)
# 16 CARD2/linker + 9 RNA + 4 in-table anchor + 3 in-prose anchor. Asserted at the end so that
# a block whose wording stops matching cannot quietly reduce the coverage.
EXPECTED = 32

def rows_by(path, key):
    return {key(r): r for r in csv.DictReader(open(path), delimiter="\t")}

def main():
    split = rows_by(RES / "hel2i_allele_split.tsv", lambda r: (r["position"], r["chain_4A2W"]))
    anchor = rows_by(RES / "duck_card_anchor_ranking.tsv",
                     lambda r: (r["human_position"], r["chain_4A2W"], r["region"]))
    text = (HERE / "RESULTS.md").read_text()
    checks, bad = [], []

    def cmp(name, doc, tsv):
        checks.append(name)
        if abs(float(doc) - float(tsv)) > 1e-9:
            bad.append(f"{name}: RESULTS.md says {doc}, derived file says {tsv}")

    table = ALLELE_TABLE.search(text)
    if not table:
        print("ERROR: the per-allele table's header no longer matches; its row count is unchecked")
        return 1
    body = [ln for ln in table.group(1).splitlines() if ln.strip()]
    if len(body) != len(LABELS):
        print(f"ERROR: the per-allele table has {len(body)} body rows but this script knows how "
              f"to check {len(LABELS)} ({', '.join(LABELS)}); a row was added or removed and "
              "its figures would go unchecked")
        return 1

    seen = 0
    for m in ROW.finditer(text):
        label = m.group(1)
        pos = LABELS[label]
        a, b = split[(pos, "A")], split[(pos, "B")]
        seen += 1
        cmp(f"{label} CARD2 chain A", m.group(2), a["min_dist_CARD2_A"])
        cmp(f"{label} CARD2 chain B", m.group(3), b["min_dist_CARD2_A"])
        cmp(f"{label} linker chain A", m.group(4), a["min_dist_CARD-helicase_linker_A"])
        cmp(f"{label} linker chain B", m.group(5), b["min_dist_CARD-helicase_linker_A"])
        rna = RNA.search(m.group(6))
        if rna:
            cmp(f"{label} RNA median", rna.group(1), a["rna_min_dist_median_A"])
            lo, hi = a["rna_min_dist_range_A"].split("-")
            cmp(f"{label} RNA range low", rna.group(2), lo)
            cmp(f"{label} RNA range high", rna.group(3), hi)
        elif a["rna_min_dist_median_A"]:
            bad.append(f"{label}: RESULTS.md quotes no RNA distance but the TSV has {a['rna_min_dist_median_A']}")
        anc = ANCHOR_IN_TABLE.search(m.group(7))
        if label.startswith("Arg109") and not anc:
            print(f"ERROR: {label} carries the anchor figures but its wording no longer matches; "
                  "4 checks would have been skipped silently")
            return 1
        if anc:
            ka, kb = anchor[(pos, "A", "CARD2")], anchor[(pos, "B", "CARD2")]
            cmp(f"{label} anchor pairs chain A", anc.group(1), ka["atom_pairs_within_4.5A_of_Hel2i"])
            cmp(f"{label} anchor min chain A", anc.group(2), ka["min_dist_to_Hel2i_A"])
            cmp(f"{label} anchor pairs chain B", anc.group(3), kb["atom_pairs_within_4.5A_of_Hel2i"])
            cmp(f"{label} anchor min chain B", anc.group(4), kb["min_dist_to_Hel2i_A"])

    if seen != len(LABELS):
        print(f"ERROR: matched {seen} of {len(LABELS)} table rows; the table format has changed")
        return 1

    prose = ANCHOR_IN_PROSE.search(text)
    if not prose:
        print("ERROR: the divergence paragraph's anchor figures no longer match the expected wording")
        return 1
    ka, kb = anchor[("109", "A", "CARD2")], anchor[("109", "B", "CARD2")]
    cmp("prose anchor pairs (chain A)", prose.group(1), ka["atom_pairs_within_4.5A_of_Hel2i"])
    cmp("prose anchor min (chain A)", prose.group(2), ka["min_dist_to_Hel2i_A"])
    # The prose attributes this figure to the OpenScientist run and asserts it equals chain B's
    # value exactly. So a mismatch here means that asserted coincidence has stopped holding, and
    # the fix is to retract the "exactly" claim -- not to edit the number to match this folder.
    cmp("prose anchor min (attributed to the run, asserted equal to chain B)", prose.group(3), kb["min_dist_to_Hel2i_A"])

    # Mismatches print before the count assertion returns, so that an edit which both reformats a
    # block and drifts a figure reports the specific wrong number as well as the lost coverage.
    for line in bad:
        print("MISMATCH", line)
    if len(checks) != EXPECTED:
        print(f"ERROR: performed {len(checks)} checks, expected {EXPECTED}; a block has gone missing")
        return 1
    print(f"{len(checks)} figures checked against results/hel2i_allele_split.tsv and "
          f"results/duck_card_anchor_ranking.tsv; {len(bad)} mismatched")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
