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
  * the only quoted sentence in section 4 that carries derived figures, all three of them:
    the conservation percentage (conservation_by_position.tsv) and the two Glu373 distances
    (variant_structure_distances.tsv) -- 3 figures. RIGI-ai-review.yaml quotes TWO sentences
    from this file as file: supporting_text, not one: that Glu373 sentence and the retraction
    beginning "So the earlier summary of this folder". The retraction carries no figures, so
    this guard has nothing to pin it to -- but it is load-bearing for just validate-quotes,
    and rewording it will fail that check. Both sentences are quoted; only one is guarded.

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
names each of them and names no other .tsv.

It also asserts that the docstring carries GUARDED_QUOTE_CLAIM verbatim, and that the
per-block counts above sum to EXPECTED -- the latter being something an earlier version of
this paragraph claimed could not be pinned -- wrongly, and eighteen lines below asserting
29 + 3 + 3. The sum is pinnable and is now pinned. Separately, read() restricts each row to the
columns SOURCES lists, so a comparison against an unlisted column fails by name instead of
leaving that list quietly incomplete. That covers the KEY reads as well as the comparisons: the
key callback is applied to the restricted row, not to the raw csv row. Reverting it to the raw
row would restore the silence this closes and nothing in the script would fail, which is why it
is recorded here and not only at the code.

Four boundaries this does NOT reach, and the first is the one with real consequence. Each is
named by its keyword below; the paragraph after them is a note on testing, not a fifth boundary.

STALENESS of the 03_ outputs. This paragraph is the authoritative statement of it; the SOURCES
comment below points here rather than repeating it, because duplicating a claim is what produced
the GUARDED_QUOTE_CLAIM and source-list drifts. Which files those are, which script writes each,
and how many come from where is in SOURCES and is not repeated here either -- restating the
mapping in prose, whether as filenames or as a count, leaves a copy that can drift from the code,
and naming the files would also cost check_prose()'s undocumented-source arm its sensitivity by
giving them a second mention in this docstring. A run of 05_ chains this check but regenerates
only its own outputs, so it compares the prose against the 03_ outputs as it finds them: a stale
03_ output passes against fresh prose, and those files hold the three Glu373 figures that reach a
curated file. Nothing is wrong as committed,
because the documented rerun block runs 01-05 in order, and this is recorded rather than
mechanised on purpose: an mtime comparison is the obvious check and is unreliable here, since a
fresh clone gives every file the checkout time and would either fire constantly or never. The
real guard is running the block in order.

The CLAIM assertion pins the docstring, the constant and the printed message to EACH OTHER, not
to the YAML: a third quote into a curated file that carried derived figures would leave all three
copies consistent and all three wrong, and only a human re-grep would notice.

A DUPLICATED key in a derived file is silent: read() builds a dict, so two rows sharing a key
collapse and the last one wins, where a row that vanishes now names itself through row(). No file
has a duplicate key today, and this is deliberately not mechanised -- it is worth knowing which
case the helper covers, not worth another assertion.

The DECOMPOSITION of the counts cannot be pinned: nothing checks that the table's share is 29
rather than 28, so these counts and the "16 + 9 + 4 + 3 + 3" comment at the EXPECTED definition
can still drift against each other while both sum correctly. Classifying checks by block would
close that; it is not done here.

A note on testing check_prose(), learned from getting it wrong: a test of the undocumented-source
arm must remove EVERY mention of a file from the docstring, and must operate on the extracted
__doc__ rather than on the file text, since the latter also contains SOURCES and the comments.

Runs under a bare interpreter: `python3 06_check_results_table.py` from this folder, with
nothing installed.
"""
import csv, pathlib, re, sys

# Deliberately not importing rigi_common: that pulls in requests and Bio.PDB to supply two
# paths, and this check should run under a bare interpreter for a reviewer without the
# project environment. It reads RESULTS.md and the files named in SOURCES, nothing else.
HERE = pathlib.Path(__file__).resolve().parent
RES = HERE / "results"

# Every derived file this script reads, and which script writes it. This dict is the authoritative
# producer mapping: how many come from 03_ rather than 05_, and which, is read from here and is
# not restated in prose anywhere. The consequence of some of them coming from 03_ while 05_ is
# what chains this check is the STALENESS boundary, stated in the module docstring above and
# deliberately not restated here either -- one copy and a pointer, since duplicating a claim is
# what produced the GUARDED_QUOTE_CLAIM and source-list drifts. read()
# below reports a missing file, and a renamed column, by name and producer rather than raising.
# producer: the script that writes it. columns: every column this script reads from it, checked
# against the header when the file is opened, so a rename in 03_/05_ is reported by name here
# instead of surfacing as a bare KeyError deep in a comparison.
#
# "every column this script reads" was itself an unchecked prose claim -- a new comparison
# against an unlisted column would reintroduce the bare KeyError while this comment still
# asserted completeness. read() therefore hands out Row dicts restricted to the listed columns,
# so an unlisted access fails against the list by name rather than silently working. The key
# callback is applied to the restricted Row too, since applying it to the raw csv row left a
# path around the restriction.
SOURCES = {
    "hel2i_allele_split.tsv": {
        "producer": "05_hel2i_allele_split.py",
        "columns": ["position", "chain_4A2W", "min_dist_CARD2_A",
                    "min_dist_CARD-helicase_linker_A", "rna_min_dist_median_A",
                    "rna_min_dist_range_A"],
    },
    "duck_card_anchor_ranking.tsv": {
        "producer": "05_hel2i_allele_split.py",
        "columns": ["human_position", "chain_4A2W", "region",
                    "atom_pairs_within_4.5A_of_Hel2i", "min_dist_to_Hel2i_A"],
    },
    "variant_structure_distances.tsv": {
        "producer": "03_variant_placement.py",
        "columns": ["variant", "pdb", "chain", "min_dist_metal_fluoride_A", "min_dist_Mg_A"],
    },
    "conservation_by_position.tsv": {
        "producer": "03_variant_placement.py",
        "columns": ["position", "frac_identical"],
    },
}

# The claim about which RESULTS.md prose a curated file quotes, stated ONCE here and used both
# in the message printed when that block stops matching and in the docstring assertion below.
# It was corrected in three separate copies over two rounds and the copy in the printed message
# was missed each time, which is what deriving it from one constant prevents.
GUARDED_QUOTE_CLAIM = "the only quoted sentence in section 4 that carries derived figures"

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
# supporting_text. What makes it the one this guard can pin is GUARDED_QUOTE_CLAIM above --
# not restated here, because restating it is how the claim came to be wrong in three places.
# Neither existing check covered it: validate-quotes pins the YAML to RESULTS.md and the table
# guard pins the table to its TSVs, so this sentence sat between them. The regex spans the
# WHOLE quoted sentence, so the guarded unit is the quoted unit: all three of its derived
# figures, the conservation percentage included.
GLU373_SENTENCE = re.compile(
    r"It is ([\d.]+) percent conserved, and sits ([\d.]+) A from the BeF3 gamma-phosphate "
    r"mimic and ([\d.]+) A from the magnesium ion in 5E3H")
# 16 CARD2/linker + 9 RNA + 4 in-table anchor + 3 in-prose anchor + 3 Glu373 sentence.
# Asserted at the end so that a block whose wording stops matching cannot quietly reduce
# the coverage.
EXPECTED = 35


def check_prose():
    """Assert every claim in the module docstring that can be checked against the code.

    Four arms, and this list is meant to stay exhaustive: adding a TSV without documenting it,
    naming one the script does not read, stating per-block counts that do not sum to EXPECTED,
    or dropping GUARDED_QUOTE_CLAIM from the docstring, each fails here. Every problem found is
    reported before returning.
    """
    doc = __doc__ or ""
    problems = []
    undocumented = [n for n in SOURCES if n not in doc]
    if undocumented:
        problems.append(f"this script reads {', '.join(sorted(undocumented))}, which its "
                        "docstring does not name")
    # `[\w.]+` needs at least one character before `.tsv`, so the bare ".tsv" in the prose
    # above is not a match and does not count as a stray name.
    stray = [n for n in set(re.findall(r"[\w.]+\.tsv", doc)) if n not in SOURCES]
    if stray:
        problems.append(f"the docstring names {', '.join(sorted(stray))}, which this script "
                        "does not read")
    # The per-block counts the docstring states must sum to EXPECTED. This pins the sum only;
    # the split between blocks is unchecked, as the docstring says.
    stated = [int(n) for n in re.findall(r"-- (\d+) figures", doc)]
    if sum(stated) != EXPECTED:
        problems.append(f"the docstring's per-block counts {stated} sum to {sum(stated)}, but "
                        f"EXPECTED is {EXPECTED}")
    # The docstring must carry GUARDED_QUOTE_CLAIM verbatim, so the prose and the printed
    # message cannot say different things about which quoted sentence is guarded.
    if GUARDED_QUOTE_CLAIM not in doc:
        problems.append(f"the docstring does not state GUARDED_QUOTE_CLAIM verbatim "
                        f"({GUARDED_QUOTE_CLAIM!r}), so it can disagree with the message that "
                        "block prints")
    # Every problem is reported before returning, so an edit that breaks two of these at once
    # does not hide one behind the other.
    for problem in problems:
        print(f"ERROR: {problem}")
    return 1 if problems else 0


class Row(dict):
    """A derived row holding only the columns SOURCES lists, so the list cannot fall behind.

    Accessing a column that is not listed raises with the fix named, instead of either working
    silently (leaving `columns` incomplete and the header check partial) or failing with a bare
    KeyError once the file changes shape.
    """

    def __init__(self, data, name):
        super().__init__(data)
        self._name = name

    def __missing__(self, column):
        raise KeyError(
            f"{column!r} is not in SOURCES['{self._name}']['columns']; add it there so the "
            f"header check covers it (or correct the column name)")


def read(name, key):
    """Load a derived TSV keyed by `key`, reporting a missing file or renamed column by name."""
    path = RES / name
    producer = SOURCES[name]["producer"]
    if not path.exists():
        print(f"ERROR: {path.relative_to(HERE)} is missing; regenerate it with {producer}")
        return None
    with open(path) as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        missing = [c for c in SOURCES[name]["columns"] if c not in (reader.fieldnames or [])]
        if missing:
            print(f"ERROR: results/{name} has no column {', '.join(missing)}; it was renamed "
                  f"or the file changed shape. Regenerate with {producer}, or update SOURCES")
            return None
        cols = SOURCES[name]["columns"]
        # The key callback is applied to the restricted Row, NOT to the raw csv row. Applying it
        # to the raw row left one path around the restriction: a key lambda reading an unlisted
        # column worked silently, which is the failure Row exists to prevent.
        rows = (Row({c: r[c] for c in cols}, name) for r in reader)
        return {key(row): row for row in rows}


def row(table, key, name, what):
    """Fetch one row, or report which derived row vanished and which script to rerun."""
    try:
        return table[key]
    except KeyError:
        print(f"ERROR: {what} ({key!r}) is missing from results/{name}; the panel or ortholog "
              f"set behind it changed. Regenerate with {SOURCES[name]['producer']}")
        return None


def main():
    # Collected, not returned on: a wrong docstring does not make the figure comparisons
    # meaningless, since SOURCES is the code's own truth rather than something read from the
    # prose. Failing at the end surfaces both classes from one run. This is the same ordering
    # rule as the MISMATCH loop below, one level out.
    prose_failed = check_prose()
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
        a = row(split, (pos, "A"), "hel2i_allele_split.tsv", f"{label} chain A")
        b = row(split, (pos, "B"), "hel2i_allele_split.tsv", f"{label} chain B")
        if a is None or b is None:
            return 1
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
            ka = row(anchor, (pos, "A", "CARD2"), "duck_card_anchor_ranking.tsv",
                     f"{label} anchor chain A")
            kb = row(anchor, (pos, "B", "CARD2"), "duck_card_anchor_ranking.tsv",
                     f"{label} anchor chain B")
            if ka is None or kb is None:
                return 1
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
    ka = row(anchor, ("109", "A", "CARD2"), "duck_card_anchor_ranking.tsv",
             "Arg109 anchor chain A")
    kb = row(anchor, ("109", "B", "CARD2"), "duck_card_anchor_ranking.tsv",
             "Arg109 anchor chain B")
    if ka is None or kb is None:
        return 1
    cmp("prose anchor pairs (chain A)", prose.group(1), ka["atom_pairs_within_4.5A_of_Hel2i"])
    cmp("prose anchor min (chain A)", prose.group(2), ka["min_dist_to_Hel2i_A"])
    # The prose attributes this figure to the OpenScientist run and asserts it equals chain B's
    # value exactly. So a mismatch here means that asserted coincidence has stopped holding, and
    # the fix is to retract the "exactly" claim -- not to edit the number to match this folder.
    cmp("prose anchor min (attributed to the run, asserted equal to chain B)",
        prose.group(3), kb["min_dist_to_Hel2i_A"])

    geom = GLU373_SENTENCE.search(text)
    if not geom:
        print(f"ERROR: the Glu373 sentence no longer matches; it is {GUARDED_QUOTE_CLAIM}, so "
              "3 checks would have been skipped silently")
        return 1
    e373 = row(vsd, ("E373A", "5E3H", "A"), "variant_structure_distances.tsv",
               "Glu373 geometry in 5E3H chain A")
    c373 = row(cons, "373", "conservation_by_position.tsv", "position 373 conservation")
    if e373 is None or c373 is None:
        return 1
    cmp("Glu373 conservation (quoted into RIGI-ai-review.yaml)", geom.group(1),
        float(c373["frac_identical"]) * 100)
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
    if prose_failed and not bad:
        # Only when the docstring is the SOLE cause. Without the `not bad` the previous version
        # printed "not on the figures" directly below a line reporting N mismatched, which
        # contradicted it and pointed the reader away from a wrong derived figure -- the fix for
        # one false last line introducing another. With both failing, the MISMATCH lines and the
        # docstring errors are already above and need no summary.
        print("FAILING on the docstring problems reported above, not on the figures")
    return 1 if (bad or prose_failed) else 0


if __name__ == "__main__":
    sys.exit(main())
