"""Find InterPro entries that interpro2go maps to both a GO term and an ancestor of it.

Written for the shadow work on issues/go-annotation/6716, which reports one such pair:
IPR014042 (Glutathione synthase, alpha-helical) carries both GO:0004363 glutathione
synthase activity and its ancestor GO:0016874 ligase activity. This script asks how
common that shape is across the whole mapping file.

Three classes are reported separately, because they do not mean the same thing:

* ``same-aspect, is_a``      -- the ancestor is reached by ``is_a`` alone and sits in the
  same GO aspect. This is the class the issue is about: the broad term adds nothing an
  annotation to the specific term does not already entail.
* ``same-aspect, part_of``   -- same aspect, but the path needs ``part_of`` (mostly CC:
  ``membrane``, ``nucleus``, photosystem parts). Still redundant under the GO annotation
  inference rules, but a curator may be making a deliberate compartment-level claim.
* ``cross-aspect``           -- an MF term that is ``part_of`` a BP term (or similar).
  GO annotation practice keeps both an MF and a BP row, so these are NOT redundancy and
  must not be counted as such. They dominate the raw numbers, which is why the raw count
  is misleading on its own.

A hit is a *candidate*, not an established error: an entry can legitimately carry a broad
term for part of its membership and a specific term for another part. Judging that needs
the entry's membership, which this script does not look at.

Usage::

    python redundant_ancestor_scan.py [path-to-interpro2go] [--tsv out.tsv]

With no path, the current mapping file is fetched from geneontology.org. The GO hierarchy
comes from oaklib's ``sqlite:obo:go`` build (downloaded on first use).
"""

from __future__ import annotations

import argparse
import collections
import re
import sqlite3
import sys
import urllib.request
from pathlib import Path

INTERPRO2GO_URL = "https://current.geneontology.org/ontology/external2go/interpro2go"
IS_A = "rdfs:subClassOf"
PART_OF = "BFO:0000050"
# Checked in this order, and the order is a rule, not an accident: the closure used by
# ``aspect()`` follows part_of as well as is_a, so an MF term that is part_of a BP term
# has both roots in it and must still count as MF (MF wins over BP wins over CC).
ASPECT_ROOTS: tuple[tuple[str, str], ...] = (
    ("GO:0003674", "MF"),
    ("GO:0008150", "BP"),
    ("GO:0005575", "CC"),
)

ROW = re.compile(r"^InterPro:(IPR\d+) (.*?) > GO:(?P<label>.*?) ; (GO:\d+)$")


def load_mappings(text: str) -> tuple[dict[str, dict[str, str]], dict[str, str], str]:
    """Parse interpro2go into {entry: {go_id: go_label}}, {entry: entry_label}, version."""
    entries: dict[str, dict[str, str]] = collections.defaultdict(dict)
    entry_labels: dict[str, str] = {}
    version = "unknown"
    for line in text.splitlines():
        if line.startswith("!"):
            if line.startswith("!version date:"):
                version = line.split(":", 1)[1].strip()
            continue
        m = ROW.match(line.rstrip())
        if not m:
            continue
        entry, entry_label, go_label, go_id = (
            m.group(1),
            m.group(2),
            m.group("label"),
            m.group(4),
        )
        entry_labels[entry] = entry_label
        entries[entry][go_id] = go_label
    return dict(entries), entry_labels, version


def go_db_path() -> Path:
    """Path to oaklib's GO sqlite build, downloading it on first use."""
    from oaklib import get_adapter

    url = str(get_adapter("sqlite:obo:go").engine.url)
    return Path(url.replace("sqlite:///", ""))


class Hierarchy:
    def __init__(self, db: Path) -> None:
        self.cur = sqlite3.connect(db).cursor()
        self._isa: dict[str, set[str]] = {}
        self._both: dict[str, set[str]] = {}
        self._aspect: dict[str, str] = {}

    def _closure(self, term: str, predicates: tuple[str, ...]) -> set[str]:
        placeholders = ",".join("?" * len(predicates))
        self.cur.execute(
            f"SELECT object FROM entailed_edge WHERE subject=? AND predicate IN ({placeholders})",
            (term, *predicates),
        )
        return {row[0] for row in self.cur.fetchall() if row[0] != term}

    def isa_ancestors(self, term: str) -> set[str]:
        if term not in self._isa:
            self._isa[term] = self._closure(term, (IS_A,))
        return self._isa[term]

    def ancestors(self, term: str) -> set[str]:
        if term not in self._both:
            self._both[term] = self._closure(term, (IS_A, PART_OF))
        return self._both[term]

    def aspect(self, term: str) -> str:
        if term not in self._aspect:
            closure = self.ancestors(term) | {term}
            self._aspect[term] = next(
                (a for root, a in ASPECT_ROOTS if root in closure), "?"
            )
        return self._aspect[term]


def scan(entries, entry_labels, hierarchy):
    """Yield (class, entry, entry_label, specific_id, specific_label, broad_id, broad_label)."""
    for entry, terms in entries.items():
        ids = set(terms)
        for specific in sorted(ids):
            for broad in sorted(hierarchy.ancestors(specific) & ids):
                if hierarchy.aspect(specific) != hierarchy.aspect(broad):
                    cls = "cross-aspect"
                elif broad in hierarchy.isa_ancestors(specific):
                    cls = "same-aspect-isa"
                else:
                    cls = "same-aspect-partof"
                yield (
                    cls,
                    entry,
                    entry_labels[entry],
                    specific,
                    terms[specific],
                    broad,
                    terms[broad],
                )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mapping_file", nargs="?", help="local interpro2go file")
    parser.add_argument("--tsv", type=Path, help="write all hits to this TSV")
    args = parser.parse_args(argv)

    if args.mapping_file:
        text = Path(args.mapping_file).read_text()
        source = args.mapping_file
    else:
        with urllib.request.urlopen(INTERPRO2GO_URL) as response:
            text = response.read().decode()
        source = INTERPRO2GO_URL

    entries, entry_labels, version = load_mappings(text)
    hierarchy = Hierarchy(go_db_path())
    hits = list(scan(entries, entry_labels, hierarchy))

    print(f"source: {source}")
    print(f"interpro2go version date: {version}")
    print(
        f"entries: {len(entries)}  mapping rows: {sum(len(v) for v in entries.values())}"
    )
    for cls in ("same-aspect-isa", "same-aspect-partof", "cross-aspect"):
        subset = [h for h in hits if h[0] == cls]
        print(
            f"\n{cls}: {len(subset)} pairs, {len({h[1] for h in subset})} entries, "
            f"{len({h[5] for h in subset})} distinct broad terms"
        )
        counts = collections.Counter((h[5], h[6]) for h in subset)
        for (go_id, label), n in counts.most_common(10):
            print(f"   {n:5d}  {go_id}  {label}")

    if args.tsv:
        with args.tsv.open("w") as out:
            out.write(
                "class\tentry\tentry_label\tspecific_id\tspecific_label\tbroad_id\tbroad_label\n"
            )
            for hit in sorted(hits):
                out.write("\t".join(hit) + "\n")
        print(f"\nwrote {len(hits)} rows to {args.tsv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
