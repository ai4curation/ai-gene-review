"""Check which cyclophilin-domain proteins retain the PPIase catalytic residues.

The question behind go-annotation 6733 is whether InterPro:IPR002130
(Cyclophilin-type peptidyl-prolyl cis-trans isomerase domain) and
InterPro:IPR024936 (Cyclophilin-type peptidyl-prolyl cis-trans isomerase)
should keep their InterPro2GO mappings to GO:0003755 peptidyl-prolyl cis-trans
isomerase activity and GO:0000413 protein peptidyl-prolyl isomerization.

The issue asserts that the Drosophila proteins matching these entries do not
have intact catalytic domains. This script tests that assertion residue by
residue, and also measures the entries' behaviour on the catalytically active
prototypes, so that "remove the term" can be compared with "restrict the
mapping".

Method
------
Each protein's cyclophilin domain is cut out using the PPIase domain boundaries
UniProt annotates on that entry, then aligned pairwise (global, BLOSUM62) to the
cyclophilin domain of human PPIA (P62937). Aligning domain to domain rather than
domain to whole protein keeps the alignment in register for the multi-domain
members, where a short reference against a long query otherwise drifts.

The residue aligned to each PPIA active-site position is reported, in the
query's own full-protein numbering. PMID:20676357 defines the extended active
site as the invariant catalytic Arg55 plus Phe60, Met61, Gln63, Ala101, Phe113,
Trp121, Leu122 and His126.

Every call carries a register check: the aligned window around the position
must be gap-free on both sides. A call that fails it is reported as unresolved
rather than as a loss, because a misaligned column looks exactly like a
substitution. Controls of known activity are included so that a silent failure
of the whole method would be visible as controls scoring wrongly.

Each entry's InterPro cross-references are recorded too, so the table shows
which proteins rules/curated/CR-0013.yaml reaches and which it excludes.

The exclusion of IPR029488 Hemingway/CFA97 rests on two named members, so the
whole intersection of IPR002130 and IPR029488 is also fetched and scored, and
its gatekeeper and His126 residues are tallied.

No result is hardcoded: sequences, domain boundaries, cross-references and set
members are fetched live from the UniProt REST API, and every reported residue
is read off the computed alignment. Results are written next to this script as
active_site_calls.json (named queries and controls) and
cfa97_subset_calls.json (the IPR029488 intersection).

Run:  uv run python cyclophilin_active_site.py
"""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from dataclasses import dataclass, asdict
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

# Human PPIA, the active prototype and the numbering frame for the active site.
REFERENCE = "P62937"

# Extended active site of the cyclophilin family, PPIA numbering, from
# PMID:20676357: "The active site of the cyclophilin family includes the
# invariant catalytic arginine (Arg55) and a highly conserved mixture of
# hydrophobic, aromatic, and polar residues including Phe60, Met61, Gln63,
# Ala101, Phe113, Trp121, Leu122, and His126".
ACTIVE_SITE = {
    55: "R",
    60: "F",
    61: "M",
    63: "Q",
    101: "A",
    113: "F",
    121: "W",
    122: "L",
    126: "H",
}

# The invariant catalytic residue. Losing it is the strongest single signal.
CATALYTIC = 55

# Position 121 is the one Davis et al. single out as diagnostic: the inactive
# human isoforms "are, along with PPIL4, the only isoforms that substitute the
# residue Trp121 with a non-histidine residue". Active PPID carries His141 here,
# so His is tolerated and anything else is not.
GATEKEEPER = 121
GATEKEEPER_TOLERATED = {"W", "H"}

# Half-width of the window that must be gap-free for a call to count.
REGISTER_FLANK = 4

QUERIES: list[tuple[str, str, str]] = [
    # (accession, label, role)
    # The eight Drosophila genes named in the issue. For CG5071, of the four
    # UniProt entries carrying the gene name only Q8IMS5 cross-references
    # IPR002130; the shorter ones (Q9VBP7, A0A0B4K7U6) carry only the B-box and
    # RING part, so they never receive the mapping at all.
    ("Q8IMS5", "Dmel CG5071", "issue"),
    ("Q9W473", "Dmel CG15767", "issue"),
    ("Q9W170", "Dmel CG3492", "issue"),
    ("Q7KV46", "Dmel CG32236", "issue"),
    ("A1Z7J3", "Dmel CG30350", "issue"),
    ("A4V1R6", "Dmel Cyp40", "issue"),
    ("Q9XYZ6", "Dmel Ppil4", "issue"),
    ("Q7KVG0", "Dmel CG3511", "issue"),
    # Active controls: tetrapeptide-active in PMID:20676357 Table 1.
    ("P62937", "human PPIA", "active control"),
    ("P23284", "human PPIB", "active control"),
    ("Q08752", "human PPID", "active control"),
    ("P30405", "human PPIF", "active control"),
    # Inactive controls: "Three cyclophilins neither bound cyclosporin nor
    # tetrapeptide: PPIL2, PPIL6, and SDCCAG-10".
    ("Q13356", "human PPIL2", "inactive control"),
    ("Q6UX04", "human CWC27 (SDCCAG-10)", "inactive control"),
    ("Q8IXY8", "human PPIL6", "inactive control"),
    # Predicted inactive, not assayed in PMID:20676357.
    ("Q8WUA2", "human PPIL4", "untested control"),
    # Drosophila active prototype, for the taxon argument.
    ("P25007", "Dmel Cyp1", "fly prototype"),
]

# The InterPro entries rules/curated/CR-0013.yaml is written on.
RULE_ANCHOR = "IPR002130"
RULE_EXCLUDED = ("IPR035538", "IPR029488")

# The excluded subset scored in full, to test the exclusion beyond its two
# named members.
SUBSET_QUERY = "xref:interpro-IPR002130 AND xref:interpro-IPR029488"

UNIPROT_TXT = "https://rest.uniprot.org/uniprotkb/{acc}.txt"
UNIPROT_STREAM = "https://rest.uniprot.org/uniprotkb/stream?{params}"

DOMAIN_LINE = re.compile(r"^FT   DOMAIN\s+(\d+)\.\.(\d+)")
INTERPRO_LINE = re.compile(r"^DR   InterPro; (IPR\d+);")

OUT_DIR = Path(__file__).resolve().parent


@dataclass
class Entry:
    """A UniProt entry reduced to what this analysis needs."""

    accession: str
    sequence: str
    domain_spans: list[tuple[int, int]]
    interpro: list[str]

    @property
    def domain_start(self) -> int:
        return self.single_span()[0]

    @property
    def domain_end(self) -> int:
        return self.single_span()[1]

    @property
    def domain(self) -> str:
        return self.sequence[self.domain_start - 1 : self.domain_end]

    @property
    def rule_fires(self) -> bool:
        """Whether CR-0013's single condition set matches this entry."""
        return RULE_ANCHOR in self.interpro and not any(
            entry in self.interpro for entry in RULE_EXCLUDED
        )

    def single_span(self) -> tuple[int, int]:
        if len(self.domain_spans) != 1:
            raise RuntimeError(
                f"{self.accession} has {len(self.domain_spans)} FT DOMAIN lines "
                "naming a PPIase domain; this analysis needs exactly one"
            )
        return self.domain_spans[0]


def fetch_entry(accession: str) -> Entry:
    """Fetch a sequence, its PPIase domain spans and its InterPro entries."""
    with urllib.request.urlopen(
        UNIPROT_TXT.format(acc=accession), timeout=60
    ) as handle:
        lines = handle.read().decode("ascii").splitlines()

    sequence_parts: list[str] = []
    in_sequence = False
    spans: list[tuple[int, int]] = []
    interpro: list[str] = []
    pending: tuple[int, int] | None = None

    for line in lines:
        if line.startswith("SQ   "):
            in_sequence = True
            continue
        if line == "//":
            in_sequence = False
            continue
        if in_sequence:
            sequence_parts.append(line.replace(" ", ""))
            continue
        interpro_match = INTERPRO_LINE.match(line)
        if interpro_match:
            interpro.append(interpro_match.group(1))
            continue
        match = DOMAIN_LINE.match(line)
        if match:
            pending = (int(match.group(1)), int(match.group(2)))
            continue
        if pending and line.startswith("FT                   ") and "PPIase" in line:
            spans.append(pending)
            pending = None

    sequence = "".join(sequence_parts)
    if not sequence:
        raise RuntimeError(f"no sequence parsed for {accession}")
    return Entry(accession, sequence, spans, sorted(interpro))


def fetch_accessions(query: str) -> list[str]:
    """All UniProtKB accessions matching a query, via the stream endpoint."""
    params = urllib.parse.urlencode(
        {"query": query, "fields": "accession", "format": "list"}
    )
    with urllib.request.urlopen(
        UNIPROT_STREAM.format(params=params), timeout=120
    ) as handle:
        return sorted(handle.read().decode("ascii").split())


def make_aligner() -> Align.PairwiseAligner:
    """A global aligner with affine gaps, for domain-to-domain comparison."""
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    aligner.target_end_gap_score = 0.0
    aligner.query_end_gap_score = 0.0
    aligner.mode = "global"
    return aligner


@dataclass
class ResidueCall:
    """What a query has at one reference active-site position."""

    ref_position: int
    ref_residue: str
    query_position: int | None
    query_residue: str | None
    in_register: bool
    window: str

    @property
    def retained(self) -> bool:
        return self.in_register and self.query_residue == self.ref_residue

    def render(self) -> str:
        if not self.in_register:
            return f"{self.ref_residue}{self.ref_position}?unresolved"
        if self.query_residue is None:
            return f"{self.ref_residue}{self.ref_position}-gap"
        mark = "=" if self.query_residue == self.ref_residue else "!"
        return (
            f"{self.ref_residue}{self.ref_position}{mark}"
            f"{self.query_residue}{self.query_position}"
        )


def analyse(
    reference: Entry, query: Entry, aligner: Align.PairwiseAligner
) -> tuple[dict[int, ResidueCall], float]:
    """Align the two domains and read off the active-site positions.

    Returns the calls keyed by reference position, and the fraction of
    reference domain residues aligned to a query residue.
    """
    alignment = aligner.align(reference.domain, query.domain)[0]
    ref_aligned, query_aligned = alignment[0], alignment[1]

    # Walk the alignment, tracking position in each full-length protein.
    ref_offset = reference.domain_start - 1
    query_offset = query.domain_start - 1
    ref_index = 0
    query_index = 0
    columns: list[tuple[int | None, int | None, str, str]] = []
    for ref_char, query_char in zip(ref_aligned, query_aligned):
        if ref_char != "-":
            ref_index += 1
        if query_char != "-":
            query_index += 1
        columns.append(
            (
                ref_offset + ref_index if ref_char != "-" else None,
                query_offset + query_index if query_char != "-" else None,
                ref_char,
                query_char,
            )
        )

    aligned_residues = sum(
        1 for ref_pos, query_pos, _, _ in columns if ref_pos and query_pos
    )
    coverage = aligned_residues / len(reference.domain)

    calls: dict[int, ResidueCall] = {}
    for column_index, (ref_pos, query_pos, ref_char, query_char) in enumerate(columns):
        if ref_pos is None or ref_pos not in ACTIVE_SITE:
            continue
        start = max(0, column_index - REGISTER_FLANK)
        stop = min(len(columns), column_index + REGISTER_FLANK + 1)
        window_ref = "".join(col[2] for col in columns[start:stop])
        window_query = "".join(col[3] for col in columns[start:stop])
        in_register = "-" not in window_ref and "-" not in window_query
        calls[ref_pos] = ResidueCall(
            ref_position=ref_pos,
            ref_residue=ref_char,
            query_position=query_pos,
            query_residue=query_char if query_char != "-" else None,
            in_register=in_register,
            window=f"{window_ref}/{window_query}",
        )
    return calls, coverage


def verdict(calls: dict[int, ResidueCall], coverage: float) -> str:
    """Summarise an active-site read as a catalytic-competence call."""
    catalytic = calls.get(CATALYTIC)
    gatekeeper = calls.get(GATEKEEPER)
    retained = sum(1 for call in calls.values() if call.retained)

    if coverage < 0.5:
        return "NO_ALIGNABLE_DOMAIN"
    if catalytic is None or not catalytic.in_register:
        return "CATALYTIC_SITE_UNRESOLVED"
    if not catalytic.retained:
        return "CATALYTIC_ARG_LOST"
    if gatekeeper is None or not gatekeeper.in_register:
        return "GATEKEEPER_UNRESOLVED"
    if gatekeeper.query_residue not in GATEKEEPER_TOLERATED:
        return "GATEKEEPER_DIVERGENT"
    # Seven of nine is the line between intact and degraded: PPID, an active
    # control, keeps eight because it carries His at the gatekeeper.
    if retained >= 7:
        return "ACTIVE_SITE_INTACT"
    return "ACTIVE_SITE_DEGRADED"


def main() -> int:
    aligner = make_aligner()
    reference = fetch_entry(REFERENCE)

    for position, expected in ACTIVE_SITE.items():
        observed = reference.sequence[position - 1]
        if observed != expected:
            raise RuntimeError(
                f"reference {REFERENCE} has {observed}{position}, "
                f"expected {expected}{position}; numbering frame has shifted"
            )

    rows = [
        score(reference, fetch_entry(accession), aligner, label, role)
        for accession, label, role in QUERIES
    ]

    header = (
        f"{'accession':<12}{'label':<28}{'role':<18}{'domain':>12}{'cov':>7}"
        f"{'kept':>6}{'unres':>7}  verdict"
    )
    print(header)
    print("-" * len(header))
    for row in rows:
        print(
            f"{row['accession']:<12}{row['label']:<28}{row['role']:<18}"
            f"{row['domain']:>12}{row['coverage']:>7}"
            f"{str(row['retained']) + '/' + str(row['of']):>6}"
            f"{row['unresolved']:>7}  {row['verdict']}"
        )
    print()
    print("InterPro entries named in CR-0013, and whether the rule fires:")
    for row in rows:
        named = [e for e in row["interpro"] if e in (RULE_ANCHOR, *RULE_EXCLUDED)]
        print(
            f"{row['accession']} {row['label']}: {' '.join(named)}"
            f"  rule_fires={row['rule_fires']}"
        )
    print()
    print("Active-site calls (reference position, = retained, ! substituted):")
    for row in rows:
        print(f"{row['accession']} {row['label']}: {row['active_site']}")
    print()
    print("Register windows at Arg55 and Trp121 (reference/query):")
    for row in rows:
        print(
            f"{row['accession']} {row['label']}\n"
            f"    Arg55  {row['calls'][str(CATALYTIC)]['window']}\n"
            f"    Trp121 {row['calls'][str(GATEKEEPER)]['window']}"
        )

    with open(OUT_DIR / "active_site_calls.json", "w") as handle:
        json.dump(rows, handle, indent=2)
        handle.write("\n")

    score_subset(reference, aligner)
    return 0


def score(
    reference: Entry,
    query: Entry,
    aligner: Align.PairwiseAligner,
    label: str,
    role: str,
) -> dict:
    """Align one entry's cyclophilin domain to PPIA's and summarise it."""
    calls, coverage = analyse(reference, query, aligner)
    return {
        "accession": query.accession,
        "label": label,
        "role": role,
        "length": len(query.sequence),
        "domain": f"{query.domain_start}..{query.domain_end}",
        "interpro": query.interpro,
        "rule_fires": query.rule_fires,
        "coverage": round(coverage, 3),
        "verdict": verdict(calls, coverage),
        "retained": sum(1 for call in calls.values() if call.retained),
        "unresolved": sum(1 for call in calls.values() if not call.in_register),
        "of": len(ACTIVE_SITE),
        "active_site": " ".join(
            calls[position].render() for position in sorted(ACTIVE_SITE)
        ),
        "calls": {
            str(position): asdict(calls[position]) for position in sorted(ACTIVE_SITE)
        },
    }


def resolved_residue(row: dict, position: int) -> str:
    """The residue at a reference position, or 'unresolved'."""
    call = row["calls"][str(position)]
    if not call["in_register"]:
        return "unresolved"
    return call["query_residue"] or "gap"


def score_subset(reference: Entry, aligner: Align.PairwiseAligner) -> None:
    """Score every member of the IPR029488 exclusion, not just the named two."""
    accessions = fetch_accessions(SUBSET_QUERY)
    scored: list[dict] = []
    skipped: list[dict] = []
    for accession in accessions:
        entry = fetch_entry(accession)
        if len(entry.domain_spans) != 1:
            # Unreviewed entries do not always carry a PPIase FT DOMAIN line, so
            # there is no domain to cut out; record them rather than guess one.
            skipped.append(
                {"accession": accession, "ppiase_domains": len(entry.domain_spans)}
            )
            continue
        scored.append(score(reference, entry, aligner, "", "IPR029488 subset"))

    gatekeeper = Counter(resolved_residue(row, GATEKEEPER) for row in scored)
    his126 = Counter(resolved_residue(row, 126) for row in scored)
    arg55 = Counter(resolved_residue(row, CATALYTIC) for row in scored)
    verdicts = Counter(row["verdict"] for row in scored)

    print()
    print(f"IPR029488 subset ({SUBSET_QUERY}): {len(accessions)} members")
    print(
        f"  scored {len(scored)}, skipped {len(skipped)} without exactly one PPIase domain"
    )
    print(f"  verdicts:          {dict(verdicts.most_common())}")
    print(f"  Trp121 gatekeeper: {dict(gatekeeper.most_common())}")
    print(f"  His126:            {dict(his126.most_common())}")
    print(f"  Arg55:             {dict(arg55.most_common())}")

    summary = {
        "query": SUBSET_QUERY,
        "members": len(accessions),
        "scored": len(scored),
        "skipped": skipped,
        "verdicts": dict(verdicts.most_common()),
        "gatekeeper_121": dict(gatekeeper.most_common()),
        "his_126": dict(his126.most_common()),
        "arg_55": dict(arg55.most_common()),
        "rows": [
            {
                key: row[key]
                for key in (
                    "accession",
                    "domain",
                    "coverage",
                    "verdict",
                    "retained",
                    "unresolved",
                    "active_site",
                )
            }
            for row in scored
        ],
    }
    with open(OUT_DIR / "cfa97_subset_calls.json", "w") as handle:
        json.dump(summary, handle, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    sys.exit(main())
