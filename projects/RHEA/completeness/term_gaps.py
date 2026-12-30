"""Inventory of staged RHEA reactions that have no matching GO term.

Reads the staged mapping set (`projects/RHEA/rhea2go.sssom.yaml`) and lists every reaction
whose row says `sssom:NoTermFound`. For each one it reports:

- the term name proposed in the mapping comment (comments name it as `'... activity'`
  after the word "propose"), and a trimmed copy of the comment that holds the judgement;
- the backing entry: the Swiss-Prot accession(s) the comment names, restricted to entries
  that actually carry the reaction, and whether that entry has a gene review here;
- how many Swiss-Prot entries carry the reaction, and how many gene reviews here cover one
  of them (subunits of one complex are separate entries, so the entry count overstates
  how many reviews a proposal needs; see SUBUNIT-PROJECTION.md and SUBUNIT-FLAGS.md);
- the broader GO term staged alongside, if any (`skos:broadMatch`);
- which of those reviews already record a matching `proposed_new_terms` entry. A match is an
  exact RHEA id in the entry, or a `proposed_name` equal to the proposed name after case and
  whitespace normalisation. Substring matches are not used, because several proposed names
  contain others (for example the deglycase and ureidoacrylate amidohydrolase families).

The SSSOM file is the source of truth; this report is generated.

Usage: python3 term_gaps.py DATA_DIR [-o TERM-GAPS.md] [--tsv term_gaps.tsv]
DATA_DIR must hold rhea2uniprot_sprot.tsv (see fetch_data.sh). Needs PyYAML
(run_all.sh uses `uv run --with pyyaml`).
"""
import argparse, collections, csv, datetime, glob, re, sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rheago_lib import load_sp  # noqa: E402

ROOT = HERE.parents[2]
PROPOSAL = re.compile(r"propos(?:e|ed|al)[^']{0,40}'([^']+)'", re.I)
ACCESSION = re.compile(r"\b([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})\b")
TRANSPORT_WORDS = ("transporter", "channel", "symporter", "antiporter", "uniporter")

ap = argparse.ArgumentParser()
ap.add_argument("data_dir")
ap.add_argument("-o", "--out", default=str(HERE / "TERM-GAPS.md"))
ap.add_argument("--tsv", default=str(HERE / "term_gaps.tsv"))
a = ap.parse_args()


def norm(s):
    return " ".join(s.lower().split())


rows = yaml.safe_load(open(ROOT / "projects/RHEA/rhea2go.sssom.yaml"))["mappings"]
by_rhea = collections.defaultdict(list)
for r in rows:
    by_rhea[r["subject_id"]].append(r)
gaps = [r for r in rows if r["object_id"] == "sssom:NoTermFound"]
assert gaps, "no NoTermFound rows found; check the SSSOM file"

sp = load_sp(a.data_dir)  # master RHEA id (digits) -> Swiss-Prot accessions
assert sum(map(len, sp.values())) > 0, "rhea2uniprot_sprot.tsv is empty"

# gene reviews keyed by UniProt accession
reviews = collections.defaultdict(list)
files = sorted(glob.glob(str(ROOT / "genes/*/*/*-ai-review.yaml")))
missing_id = []
for f in files:
    with open(f) as fh:
        head = fh.read(2000)
    m = re.search(r"^id:\s*(?:UniProtKB:)?(\S+)", head, re.M)
    if not m:  # the top-level id is not always near the top (e.g. after alternative_products)
        m = re.search(r"^id:\s*(?:UniProtKB:)?(\S+)", open(f).read(), re.M)
    if m:
        reviews[m.group(1)].append(Path(f))
    else:
        missing_id.append(f)
if missing_id:
    print(f"warning: {len(missing_id)} reviews with no top-level id near the top, e.g. {missing_id[0]}", file=sys.stderr)

_props = {}
unparseable = []


def proposals(path):
    if path not in _props:
        try:
            _props[path] = yaml.safe_load(open(path)).get("proposed_new_terms") or []
        except yaml.YAMLError as e:
            unparseable.append(str(path))
            print(f"warning: cannot parse {path}: {e}", file=sys.stderr)
            _props[path] = []
    return _props[path]


def matches(entry, rid, name):
    if re.search(re.escape(rid) + r"(?!\d)", yaml.safe_dump(entry)):
        return True
    return bool(name) and norm(entry.get("proposed_name") or "") == norm(name)


def label(p):
    return f"{p.parent.parent.name}/{p.parent.name}"


out = []
for g in gaps:
    rid = g["subject_id"]
    num = rid.split(":")[1]
    comment = g.get("comment", "") or ""
    m = PROPOSAL.search(comment)
    name = m.group(1) if m else ""
    broad = [r for r in by_rhea[rid] if r["predicate_id"] == "skos:broadMatch"]
    accs = sp.get(num, set())
    named = [x for x in dict.fromkeys(ACCESSION.findall(comment)) if x in accs]
    named_revs = sorted({label(p) for x in named for p in reviews.get(x, [])})
    revs, with_prop = set(), set()
    for acc in accs:
        for p in reviews.get(acc, []):
            revs.add(label(p))
            if any(matches(t, rid, name) for t in proposals(p)):
                with_prop.add(label(p))
    if any(w in name.lower() for w in TRANSPORT_WORDS):
        kind = "transport"
    elif "(in)" in g["subject_label"] or "(out)" in g["subject_label"]:
        kind = "ion-translocating"
    else:
        kind = "catalytic"
    rationale = re.sub(r"\s+", " ", comment).strip()
    out.append({
        "rhea": rid, "kind": kind, "n_swissprot": len(accs), "n_reviews": len(revs),
        "proposed_name": name,
        "named_entry": ";".join(named), "named_entry_reviews": ";".join(named_revs),
        "broad": ";".join(f'{r["object_id"]} {r.get("object_label", "")}' for r in broad),
        "reviews": ";".join(sorted(revs)), "reviews_with_proposal": ";".join(sorted(with_prop)),
        "rationale": rationale[:300] + ("..." if len(rationale) > 300 else ""),
        "equation": g["subject_label"],
    })
out.sort(key=lambda r: (-r["n_swissprot"], r["rhea"]))

with open(a.tsv, "w") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t")
    w.writeheader(); w.writerows(out)

n = len(out)
kinds = collections.Counter(r["kind"] for r in out)
named_count = sum(1 for r in out if r["proposed_name"])
backing_named = sum(1 for r in out if r["named_entry"])
backing_reviewed = sum(1 for r in out if r["named_entry_reviews"])
any_reviewed = sum(1 for r in out if r["reviews"])
proposed = sum(1 for r in out if r["reviews_with_proposal"])
today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def cell(text):
    return text.replace("|", "\\|")


lines = [
    "---",
    "title: RHEA reactions with no matching GO term",
    "---",
    "",
    "# RHEA reactions with no matching GO term",
    "",
    "**Parent:** [RHEA Swiss-Prot completeness](../RHEA-SWISSPROT-COMPLETENESS.md)",
    "",
    f"Generated by `term_gaps.py` on {today} from `../rhea2go.sssom.yaml`, the Rhea "
    "`rhea2uniprot_sprot.tsv` snapshot fetched by `fetch_data.sh`, and the gene reviews in this "
    "repository at that time. Do not edit by hand.",
    "",
    f"- Staged reactions with `sssom:NoTermFound`: {n} ({kinds['catalytic']} catalytic, "
    f"{kinds['ion-translocating']} ion-translocating redox or other coupled reactions, "
    f"{kinds['transport']} transport).",
    f"- With a broader GO term staged alongside: {sum(1 for r in out if r['broad'])}.",
    f"- Whose mapping comment names a proposed term: {named_count}.",
    f"- Whose comment names a backing Swiss-Prot entry that carries the reaction: {backing_named}; "
    f"of those, the named entry has a gene review here: {backing_reviewed}.",
    f"- With any gene review here for a Swiss-Prot entry carrying the reaction: {any_reviewed}.",
    f"- With a review that already records a matching `proposed_new_terms` entry: {proposed}.",
    "",
    "The **Backing entry** column is the place to record a proposal. The **All reviews** column is a "
    "plain accession join and includes entries that only incidentally carry the reaction (for "
    "example ion channels with a permeant-species Rhea row, or a protein whose activity is a "
    "different kind of transfer); do not treat it as the action target. Subunits of one complex "
    "are separate Swiss-Prot entries, so a large entry count can mean one complex; see "
    "[SUBUNIT-PROJECTION.md](SUBUNIT-PROJECTION.md) and [SUBUNIT-FLAGS.md](SUBUNIT-FLAGS.md).",
    "",
    "Sorted by the number of Swiss-Prot entries carrying the reaction. Reviews in bold already "
    "carry a matching `proposed_new_terms` entry. The full mapping comment is in `term_gaps.tsv` "
    "(`rationale`) and in the SSSOM file.",
    "",
    "| Reaction | Kind | Swiss-Prot entries | Reviews | Proposed name | Backing entry (review) | Broader term staged | All reviews |",
    "|---|---|---|---|---|---|---|---|",
]
for r in out:
    withp = set(r["reviews_with_proposal"].split(";")) if r["reviews_with_proposal"] else set()

    def fmt(xs):
        return ", ".join(f"**{x}**" if x in withp else x for x in xs)

    revs = r["reviews"].split(";") if r["reviews"] else []
    nrevs = r["named_entry_reviews"].split(";") if r["named_entry_reviews"] else []
    backing = r["named_entry"] + (f" ({fmt(nrevs)})" if nrevs else "")
    lines.append(f'| {r["rhea"]} | {r["kind"]} | {r["n_swissprot"]} | {r["n_reviews"]} | '
                 f'{cell(r["proposed_name"])} | {cell(backing)} | {cell(r["broad"])} | {fmt(revs)} |')
lines.append("")
Path(a.out).write_text("\n".join(lines))
print(f"{n} gaps; kinds {dict(kinds)}; named {named_count}; backing named {backing_named}, "
      f"reviewed {backing_reviewed}; any review {any_reviewed}; with proposal {proposed}; "
      f"unparseable reviews {len(unparseable)}", file=sys.stderr)
