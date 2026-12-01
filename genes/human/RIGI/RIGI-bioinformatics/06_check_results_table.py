#!/usr/bin/env python
"""Assert that the figures RESULTS.md quotes come from the derived TSVs.

Written because two of them once did not: the Arg109 chain-B cells were typed by hand into
the per-allele table and appear in no derived output. The first version of this script
checked only the CARD2 and linker columns while its docstring claimed to check every
numeric cell, which was the same kind of overclaim.

What it checks, exactly:

  * the per-allele table in section 4 -- its four rows and every numeric figure in them:
    both CARD2 minima and both CARD-helicase-linker minima (hel2i_allele_split.tsv), the
    RNA median and range where a row has one (hel2i_allele_split.tsv), and the Arg109
    anchor pair counts and minima carried in the reading column
    (duck_card_anchor_ranking.tsv) -- 29 figures in all;
  * the same four anchor figures where the divergence paragraph outside the table restates
    them, less the one pair count that has no local counterpart -- 3 figures;
  * the one sentence in section 4 that a curated file quotes, all three of its figures:
    the conservation percentage (conservation_by_position.tsv) and the two Glu373 distances
    (variant_structure_distances.tsv) -- 3 figures.

Everything else in RESULTS.md is unchecked: the free prose of the reading column (as
distinct from the anchor figures inside it, which are checked), and every other number in
sections 1-5 -- in section 4 that still means the rest of the ATPase geometry, the
helicase-closure RMSDs, the other conservation percentages and the whole gnomAD/ClinVar
subsection. The totals above sum to EXPECTED.

Comparison is numeric, not textual, so that 2.4 in a TSV matches 2.40 in the prose. Exit
code 1 on any mismatch, and also if a block it expects to find has stopped matching, so that
reformatting cannot silently turn the check into a no-op: every block is protected, and the
number of checks performed is asserted against EXPECTED. Coverage is asserted in both
directions -- a row that stops matching is caught by the per-block guards, and a row *added*
to the table is caught by counting its body rows generically and requiring that count to
equal the number of labels this script knows how to check.

Two notes on this docstring, because it has twice been the thing that was wrong. It once
named the covered region by section number and excluded "sections 1, 2, 4 and 5"; correcting
the table's own section from 3 to 4 dropped section 4 out of that list and so overstated the
coverage. It then said the script reads "the two derived TSVs" after a third was added. Both
were prose no assertion could reach. So the sources are now declared once in SOURCES, used
to read the files and to print the summary, and check_prose() asserts that this docstring
names each of them and names no other .tsv -- which is the one part of this text that can be
pinned to the code. The coverage counts above still cannot be, and remain prose.

Runs under a bare interpreter: `python3 06_check_results_table.py` from this folder, with
nothing installed.
"""
import csv, pathlib, re, sys

# Deliberately not importing rigi_common: that pulls in requests and Bio.PDB to supply two
# paths, and this check should run under a bare interpreter for a reviewer without the
# project environment. It reads RESULTS.md and the files named in SOURCES, nothing else.
HERE = pathlib.Path(__file__).resolve().parent
RES = HERE / "results"

# Every derived file this script reads, and which script writes it. Note that 05_ chains a
# call to this one, so a run of 05_ compares the prose against variant_structure_distances.tsv
# and conservation_by_position.tsv without regenerating them -- they come from 03_. The
# documented rerun block runs 01-05 in order, so that is consistent as committed; read() below
# reports a missing file and names its producer rather than raising FileNotFoundError.
SOURCES = {
    "hel2i_allele_split.tsv": "05_hel2i_allele_split.py",
    "duck_card_anchor_ranking.tsv": "05_hel2i_allele_split.py",
    "variant_structure_distances.tsv": "03_variant_placement.py",
    "conservation_by_position.tsv": "03_variant_placement.py",
}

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
# Section 4's Glu373 sentence, which RIGI-ai-review.yaml quotes verbatim as a file:
# supporting_text -- the only RESULTS.md prose a curated file depends on. Neither existing
# check covered it: validate-quotes pins the YAML to RESULTS.md and the table guard pins the
# table to its TSVs, so this sentence sat between them. The regex spans the WHOLE quoted
# sentence, so the guarded unit is the quoted unit: all three of its derived figures, the
# conservation percentage included.
GLU373_SENTENCE = re.compile(
    r"It is ([\d.]+) percent conserved, and sits ([\d.]+) A from the BeF3 gamma-phosphate "
    r"mimic and ([\d.]+) A from the magnesium ion in 5E3H")
# 16 CARD2/linker + 9 RNA + 4 in-table anchor + 3 in-prose anchor + 3 Glu373 sentence.
# Asserted at the end so that a block whose wording stops matching cannot quietly reduce
# the coverage.
EXPECTED = 35


def check_prose():
    """Assert the docstring's source list matches SOURCES, in both directions.

    This is the only claim in the docstring that can be checked against the code, and it is
    the one that has drifted twice. Adding a TSV without documenting it, or naming one the
    script does not read, fails here.
    """
    doc = __doc__ or ""
    undocumented = [n for n in SOURCES if n not in doc]
    stray = [n for n in set(re.findall(r"[\w.]+\.tsv", doc)) if n not in SOURCES]
    if undocumented or stray:
        if undocumented:
            print(f"ERROR: this script reads {', '.join(sorted(undocumented))}, which its "
                  "docstring does not name")
        if stray:
            print(f"ERROR: the docstring names {', '.join(sorted(stray))}, which this script "
                  "does not read")
        return 1
    return 0


def read(name, key):
    """Load a derived TSV into a dict keyed by `key`, or report it missing by name."""
    path = RES / name
    if not path.exists():
        print(f"ERROR: {path.relative_to(HERE)} is missing; regenerate it with "
              f"{SOURCES[name]}")
        return None
    with open(path) as fh:
        return {key(r): r for r in csv.DictReader(fh, delimiter="\t")}


def main():
    if check_prose():
        return 1
    split = read("hel2i_allele_split.tsv", lambda r: (r["position"], r["chain_4A2W"]))
    anchor = read("duck_card_anchor_ranking.tsv",
                  lambda r: (r["human_position"], r["chain_4A2W"], r["region"]))
    vsd = read("variant_structure_distances.tsv",
               lambda r: (r["variant"], r["pdb"], r["chain"]))
    cons = read("conservation_by_position.tsv", lambda r: r["position"])
    if None in (split, anchor, vsd, cons):
        return 1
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

    geom = GLU373_SENTENCE.search(text)
    if not geom:
        print("ERROR: the Glu373 sentence no longer matches; it is the one RESULTS.md sentence a "
              "curated file quotes, so 3 checks would have been skipped silently")
        return 1
    e373 = vsd[("E373A", "5E3H", "A")]
    cmp("Glu373 conservation (quoted into RIGI-ai-review.yaml)", geom.group(1),
        float(cons["373"]["frac_identical"]) * 100)
    cmp("Glu373 distance to BeF3 (quoted into RIGI-ai-review.yaml)", geom.group(2),
        e373["min_dist_metal_fluoride_A"])
    cmp("Glu373 distance to Mg (quoted into RIGI-ai-review.yaml)", geom.group(3),
        e373["min_dist_Mg_A"])

    # Mismatches print before the count assertion returns, so that an edit which both reformats a
    # block and drifts a figure reports the specific wrong number as well as the lost coverage.
    for line in bad:
        print("MISMATCH", line)
    if len(checks) != EXPECTED:
        print(f"ERROR: performed {len(checks)} checks, expected {EXPECTED}; a block has gone missing")
        return 1
    sources = ", ".join(f"results/{n}" for n in SOURCES)
    print(f"{len(checks)} figures checked against {sources}; {len(bad)} mismatched")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
