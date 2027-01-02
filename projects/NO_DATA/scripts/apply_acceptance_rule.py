"""Apply the NO_DATA acceptance rule to reviewed ND rows from a decision table.

The rule (projects/NO_DATA.md): an ND row is ACCEPT unless literature on this
gene product, in this species, identifies a function in that aspect. The
decisions live in ``projects/NO_DATA/data/nd-decisions.yaml``; most were made
by reading each ND row and the review's other rows in the same aspect, not by
a new literature search, and the generated text says so. A decision with
``searched`` (e.g. ``PubMed, 2026-11-14``) rests on a search recorded in the
gene's notes file, and the generated reason says that instead.

For each decision the script restores the ND row as it was before the pass
(``ORIGINAL_COMMITS``), drops any NEW row an earlier run generated, and then
edits only that row's review block:

- ``STALE``: the earlier REMOVE/MODIFY stays, or ``action`` replaces an
  earlier UNDECIDED; ``nd_case: STALE`` is added, ``note`` is appended to the
  reason, ``quotes`` to the support, and ``summary``, when given, replaces it.
  On either path, ``reason`` replaces the generated or earlier reason (and then
  ``note`` is not used), and ``source_defects`` is written to the review.
  Decisions for rows of one review must pin the same ``restore_from``.
- ``ACCEPT``: action becomes ACCEPT and the reason is rewritten; ``quotes``,
  when given, become its ``supported_by`` (the record of the literature search). The summary
  is rewritten when the earlier action was MODIFY (it argued for the
  replacement) or it says the ND is obsolete (``SUMMARY_CONFLICT``), or as
  ``rewrite_summary`` in the table says; otherwise it is kept. ``proposed_replacement_terms`` and
  ``supported_by`` are dropped: those quotes argued for the earlier action.
  ``nd_case`` is TRUE_GAP when the review has a BIOLOGY gap for the aspect,
  INFERABLE when a retained inferred row or a new row covers it, and is left
  unset otherwise. With ``new_row``, the replacement term becomes its own NEW
  row carrying the earlier quotes; ``new_row.note`` is appended to its reason
  and ``new_row.quotes`` to its support (a caveat the earlier text lacked).

The restore step reads the pre-pass rows from git. ``ORIGINAL_COMMITS`` were
squash-merged into ``main`` (PR 5416), so they are reachable only from the
history of the ``claude/happy-cray-yngr26`` branch; fetch it before
re-running for genes from the first passes. ``1593c9d31e`` is on ``main``: it
holds the pre-pass rows of the reviews merged after the pass and swept on
2026-11-15. A decision may name its own commit in ``restore_from``, which is
tried first: rows swept on 2026-12-31 pin main's ``1596bee52e``, because the
older commits hold an earlier wording of some of them.

Pass gene prefixes to apply only those decisions. Run from the repository
root, then ``just backfill-record-sections`` on the changed reviews to restore
``record_section`` on restored UniProt quotes:
    uv run python projects/NO_DATA/scripts/apply_acceptance_rule.py mouse/Krtap
"""

from __future__ import annotations

import copy
import io
import re
import subprocess
import textwrap
from collections import defaultdict
from pathlib import Path

import yaml
from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import FoldedScalarString

ROOT = Path(__file__).resolve().parents[3]
DECISIONS = ROOT / "projects" / "NO_DATA" / "data" / "nd-decisions.yaml"

#: The commit before each pass touched a review: the first pass (2026-10-24),
#: the follow-up over reviews merged from main (2026-10-26), and the mouse
#: Krtap reviews (2026-11-06, from main after the squash merge of PR 5416; the
#: two earlier commits are no longer on main, so re-run those genes only from a
#: clone that still has them).
ORIGINAL_COMMITS = ("589ca34bd7", "d2fa590c5f", "ce73640bac", "1593c9d31e")

ROOT_ASPECT = {"GO:0003674": "MF", "GO:0008150": "BP", "GO:0005575": "CC"}
ASPECT_NAME = {"MF": "molecular function", "BP": "biological process", "CC": "cellular component"}
MATCHING_DARK = {
    "MF": {"MF_DARK", "WHOLLY_DARK"},
    "BP": {"BP_DARK", "WHOLLY_DARK"},
    "CC": {"CC_DARK", "WHOLLY_DARK"},
}
INFERRED = {"IBA", "IBD", "IKR", "IRD", "ISS", "ISO", "ISA", "ISM", "IGC", "RCA", "IEA"}
RETAINED = {"ACCEPT", "KEEP_AS_NON_CORE", "NEW", "MODIFY", "TOO_GENERAL"}
#: Summaries of NEW rows this script generates (current and earlier wording).
GENERATED_NEW_ROW = ("proposed during the NO_DATA re-action pass",
                     "moved from the ND row it was proposed to replace")
#: Sentences of an earlier MODIFY reason that argue about the ND row or name the
#: earlier action; they are not carried into the NEW row's reason.
ND_CLAUSE = re.compile(
    r"\bND\b|placeholder|superseded|out of date|outdated|\bearlier\b"
    r"|\broot (?:term|row|annotation|MF|BP|CC)\b"
    r"|\b(?:MODIFY|REMOVE|KEEP_AS_NON_CORE|TOO_GENERAL|UNDECIDED|MARK_AS_OVER_ANNOTATED)\b",
    re.I,
)
#: Sentence boundary that does not split abbreviations such as "S. pombe",
#: "e.g." or "et al.".
SENTENCE_END = re.compile(r"(?<=[.!?])(?<! [A-Z]\.)(?<!\([A-Z]\.)(?<!e\.g\.)(?<!i\.e\.)(?<!al\.)\s+")
#: An earlier summary that says the ND is obsolete conflicts with ACCEPT and is
#: rewritten; any other earlier summary is kept.
SUMMARY_CONFLICT = re.compile(
    r"supersed|stale|outdated|out of date|obsolete|no longer|redundant|removed|"
    r"should not be retained|should be removed|be replaced|is replaced|uninformative|"
    r"carries no|understates|\bremove|entailed|more specifically than|now known|"
    r"now contains|now carries|GOA now|now has|can now|should be replaced|retire|"
    r"now characteri[sz]ed|well-documented|well characteri[sz]ed",
    re.I,
)


def summary_text(aspect: str) -> str:
    return (
        f"Root {ASPECT_NAME[aspect]} ND annotation: when it was made, no "
        f"{ASPECT_NAME[aspect]} had been curated for this gene product from literature."
    )


def reason_text(aspect: str, earlier: str, note: str | None, new_label: str | None,
                searched: str | None = None) -> str:
    """Reason for an accepted ND row; ``searched`` names a recorded literature search.

    >>> "not from a new" in reason_text("MF", "MODIFY", None, None)
    True
    >>> reason_text("MF", "MODIFY", None, None, "PubMed, 2026-11-14").split(". ")[2]
    "A literature search (PubMed, 2026-11-14) is recorded in the gene's notes file"
    """
    how = (
        f"A literature search ({searched}) is recorded in the gene's notes file."
        if searched else
        "This was judged from the review's own content during the NO_DATA re-action "
        "pass, not from a new literature search."
    )
    parts = [
        "ACCEPT under the ND acceptance rule (projects/NO_DATA.md). The evidence this "
        f"review cites for the {ASPECT_NAME[aspect]} is inferred (from orthologs, family "
        "membership or sequence features) or comes from other species; none of it is "
        f"literature on this gene product in this species. {how} Earlier action: {earlier}."
    ]
    if note:
        parts.append(note)
    if new_label:
        parts.append(f"The term the earlier MODIFY proposed, {new_label}, is kept as its own NEW row.")
    return " ".join(parts)


def new_row_reason(label: str, evidence: str, old_reason: str, inherit: bool) -> str:
    """Reason for a generated NEW row.

    Sentences of the earlier reason are inherited only when it argued for this one
    term (``inherit``), and never those about the ND row or the earlier action.

    >>> new_row_reason("x", "ISS", "The ND row records Y, but family data establish X.", True)[-24:]
    'Family data establish X.'
    >>> new_row_reason("x", "ISS", "The root term is replaced, and no Y term is proposed: Z.", True)[-25:]
    'No Y term is proposed: Z.'
    >>> new_row_reason("x activity", "ISS", "Known in S. pombe (Apc2). The ND is stale.", True)
    'X activity is inferred for this gene product (ISS), not shown for it experimentally; \
the ND row for the aspect therefore stays (projects/NO_DATA.md). Known in S. pombe (Apc2).'
    """
    text = " ".join(old_reason.split())
    # Keep the argument of a sentence that opens on the ND row ("The ND row
    # records that ..., but KAP-family literature establishes ...").
    # The same holds for "The root term is replaced ..., and no binding term is
    # proposed: ...", whose second clause is a separate judgement.
    text = re.sub(r"\bThe ND (?:row|placeholder)[^.]*?, but (\w)", lambda m: m.group(1).upper(), text)
    text = re.sub(r"\bThe root (?:term|row)[^.:]*?, (?:and|but) (\w)", lambda m: m.group(1).upper(), text)
    kept = [
        # On a NEW row the term is no longer a replacement for anything.
        re.sub(r"\breplacement for the (?:uninformative )?root(?: term)?\b", "term",
               re.sub(r"\b([Tt])he replacement\b", lambda m: f"{m.group(1)}he term", s))
        for s in SENTENCE_END.split(text)
        if inherit and s and not ND_CLAUSE.search(s)
    ]
    head = (
        f"{label[:1].upper()}{label[1:]} is inferred for this gene product ({evidence}), not shown for it "
        "experimentally; the ND row for the aspect therefore stays (projects/NO_DATA.md)."
    )
    return " ".join([head, *kept])


def folded_scalar(text: str, width: int = 80) -> FoldedScalarString:
    """``text`` as a folded block scalar (``>-``), so a colon never forces quoting.

    >>> folded_scalar("a: b c", width=4).fold_pos
    [4]
    """
    lines = textwrap.wrap(text, width, break_on_hyphens=False)
    scalar = FoldedScalarString(" ".join(lines))
    scalar.fold_pos = [sum(len(x) + 1 for x in lines[:i]) - 1 for i in range(1, len(lines))]
    return scalar


def folded(key: str, text: str, pad: str) -> list[str]:
    width = 88 - len(pad) - 2
    return [f"{pad}{key}: >-\n"] + [
        f"{pad}  {w}\n" for w in textwrap.wrap(text, width, break_on_hyphens=False)
    ]


def blocks(text: str, rt: YAML) -> tuple[list[str], list[int], list]:
    """Lines, the start line of each annotation plus the list end, and the annotations."""
    doc = rt.load(text)
    anns = doc["existing_annotations"]
    keys = list(doc.keys())
    after = keys[keys.index("existing_annotations") + 1:]
    lines = text.splitlines(keepends=True)
    end = doc.lc.key(after[0])[0] if after else len(lines)
    return lines, [a.lc.line for a in anns] + [end], list(anns)


def rewrite_review(block: list[str], drop: set[str], replace: dict[str, list[str]],
                   nd_case: str | None) -> list[str]:
    """Edit one annotation's review section; all other lines are left untouched."""
    ind = block[0].index("-") + 2
    pad, child = " " * ind, " " * (ind + 2)
    key = re.compile(rf"^{child}([a-z_]+):")
    start = next(i for i, line in enumerate(block) if line.startswith(f"{pad}review:"))
    end = next((i for i in range(start + 1, len(block))
                if block[i].strip() and len(block[i]) - len(block[i].lstrip()) <= ind), len(block))
    while end > start + 1 and not block[end - 1].strip():
        end -= 1
    sections: list[tuple[str, list[str]]] = []
    for line in block[start + 1:end]:
        m = key.match(line)
        if m:
            sections.append((m.group(1), [line]))
        else:
            sections[-1][1].append(line)
    out = []
    for name, body in sections:
        if name in drop or name == "nd_case":
            continue
        out.append(replace.pop(name, body))
    out.extend(replace.values())
    if nd_case:
        out.append([f"{child}nd_case: {nd_case}\n"])
    return block[:start + 1] + [line for body in out for line in body] + block[end:]


def move_dangling_anchors(text: str, original: str) -> str:
    """Re-home anchors defined in dropped sections at their first remaining alias.

    The anchored node is copied from ``original`` and placed, re-indented, where
    the first alias stood, so the rest of the file still resolves.
    """
    defined = set(re.findall(r"&(id\d+)", text))
    dangling = sorted({a for a in re.findall(r"\*(id\d+)", text) if a not in defined})
    lines = text.splitlines(keepends=True)
    o_lines = original.splitlines(keepends=True)
    for anchor in dangling:
        i = next(k for k, ln in enumerate(o_lines) if re.search(rf"- &{anchor}\s*$", ln))
        base = len(o_lines[i]) - len(o_lines[i].lstrip()) + 2
        body = []
        for ln in o_lines[i + 1:]:
            if ln.strip() and len(ln) - len(ln.lstrip()) < base:
                break
            body.append(ln[base:])
        j = next(k for k, ln in enumerate(lines) if re.search(rf"\*{anchor}\s*$", ln))
        ind = len(lines[j]) - len(lines[j].lstrip()) + 2
        lines[j] = lines[j].replace(f"*{anchor}", f"&{anchor}")
        lines[j + 1:j + 1] = [(" " * ind + b) if b.strip() else b for b in body]
    return "".join(lines)


def core_function_report(decisions: list[dict], aspect_of) -> list[str]:
    """ACCEPT decisions whose review's core functions cite a PMID in the same aspect.

    Same-species experimental evidence often sits in ``core_functions`` rather
    than in the annotation rows, so each such decision needs a reading: a
    ``note`` records that it was checked (2026-10-31) and why the paper does not
    make the ND stale.
    """
    out = []
    for d in decisions:
        if d["decision"] != "ACCEPT" or d.get("note"):
            continue
        organism, gene = d["gene"].split("/")
        doc = yaml.safe_load((ROOT / f"genes/{organism}/{gene}/{gene}-ai-review.yaml").read_text())
        for cf in doc.get("core_functions") or []:
            terms = [cf.get(k) for k in ("molecular_function", "contributes_to_molecular_function")]
            for k in ("directly_involved_in", "locations", "in_complex"):
                terms += list(cf.get(k) or [])
            pmids = sorted({str(s.get("reference_id")) for s in cf.get("supported_by") or []
                            if str(s.get("reference_id", "")).startswith(("PMID:", "DOI:"))})
            if pmids and any(isinstance(t, dict) and aspect_of(t.get("id")) == d["aspect"] for t in terms):
                out.append(f"{d['gene']} {d['aspect']}: core function cites {', '.join(pmids)}")
                break
    return out


def dump_section(name: str, value: list, child: str, rt: YAML) -> list[str]:
    """A ``name`` section holding ``value``, indented for a review block."""
    buf = io.StringIO()
    rt.dump({name: value}, buf)
    return [f"{child}{ln.rstrip()}\n" for ln in buf.getvalue().splitlines()]


def dump_quotes(quotes: list, child: str, rt: YAML) -> list[str]:
    """A ``supported_by`` section for ``quotes``, indented for a review block."""
    return dump_section("supported_by", quotes, child, rt)


def main(only: list[str]) -> None:
    """Apply the decisions; with ``only``, just the genes named (or prefixed) there."""
    from ai_gene_review.validation.action_consistency import go_ancestors

    ancestors = go_ancestors()

    def aspect_of(term_id: str) -> str | None:
        if term_id in ROOT_ASPECT:
            return ROOT_ASPECT[term_id]
        anc = ancestors(term_id)
        return next((v for k, v in ROOT_ASPECT.items() if k in anc), None)

    decisions = yaml.safe_load(DECISIONS.read_text())["decisions"]
    by_file: dict[str, dict[str, dict]] = defaultdict(dict)
    for d in decisions:
        if only and not any(d["gene"].startswith(prefix) for prefix in only):
            continue
        organism, gene = d["gene"].split("/")
        by_file[f"genes/{organism}/{gene}/{gene}-ai-review.yaml"][d["term"]] = d

    rt = YAML()
    rt.indent(mapping=2, sequence=2, offset=0)
    rt.width = 88
    problems = []
    for rel, terms in sorted(by_file.items()):
        path = ROOT / rel
        original = None
        # A decision's ``restore_from`` names the commit that holds its pre-pass
        # row; it is tried before ORIGINAL_COMMITS, whose first match can be an
        # older wording of a row that was edited before it was swept.
        pinned = sorted({d["restore_from"] for d in terms.values() if d.get("restore_from")})
        if len(pinned) > 1:
            # The restore reads one version of the file, so its rows must share a pin.
            problems.append(f"{rel}: decisions pin different restore_from commits {pinned}")
            continue
        for commit in [*pinned, *ORIGINAL_COMMITS]:
            shown = subprocess.run(["git", "show", f"{commit}:{rel}"], capture_output=True,
                                   text=True, cwd=ROOT)
            doc = yaml.safe_load(shown.stdout) if shown.returncode == 0 else None
            if doc and any(
                a.get("evidence_type") == "ND" and a["term"]["id"] in terms
                and (a.get("review") or {}).get("action") == terms[a["term"]["id"]]["earlier_action"]
                for a in doc.get("existing_annotations") or []
            ):
                original = shown.stdout
                break
        if original is None:
            problems.append(f"{rel}: no pre-pass version found")
            continue

        text = path.read_text()
        lines, starts, anns = blocks(text, rt)
        o_lines, o_starts, o_anns = blocks(original, rt)
        o_block = {
            a["term"]["id"]: o_lines[o_starts[i]:o_starts[i + 1]]
            for i, a in enumerate(o_anns) if a.get("evidence_type") == "ND"
        }
        o_parsed = {a["term"]["id"]: a for a in yaml.safe_load(original)["existing_annotations"]
                    if a.get("evidence_type") == "ND"}
        parsed = yaml.safe_load(text)
        doc_gaps = list(parsed.get("knowledge_gaps") or [])
        for cf in parsed.get("core_functions") or []:
            doc_gaps += list(cf.get("knowledge_gaps") or [])
        biology = [g for g in doc_gaps if "BIOLOGY" in (g.get("gap_kind") or [])]

        out: list[str] = []
        additions = []
        for i, ann in enumerate(anns):
            block = lines[starts[i]:starts[i + 1]]
            summary = str((ann.get("review") or {}).get("summary") or "")
            if any(m in summary for m in GENERATED_NEW_ROW):
                continue
            term = ann["term"]["id"]
            d = terms.get(term) if ann.get("evidence_type") == "ND" else None
            if d is None:
                out.append("".join(block))
                continue
            block = o_block[term]
            o_review = o_parsed[term].get("review") or {}
            if d["decision"] == "STALE":
                child = " " * (block[0].index("-") + 4)
                replace: dict[str, list[str]] = {}
                if d.get("action"):
                    replace["action"] = [f"{child}action: {d['action']}\n"]
                if d.get("summary"):
                    replace["summary"] = folded("summary", d["summary"], child)
                if d.get("reason"):
                    replace["reason"] = folded("reason", d["reason"], child)
                elif d.get("note"):
                    earlier = " ".join(str(o_review.get("reason") or "").split())
                    replace["reason"] = folded("reason", f"{earlier} NO_DATA re-check: {d['note']}".strip(), child)
                if d.get("quotes"):
                    quotes = list(o_review.get("supported_by") or []) + d["quotes"]
                    replace["supported_by"] = dump_quotes(quotes, child, rt)
                if d.get("source_defects"):
                    replace["source_defects"] = dump_section("source_defects", d["source_defects"], child, rt)
                out.append("".join(rewrite_review(block, set(), replace, "STALE")))
                continue
            aspect = d["aspect"]
            ind = block[0].index("-") + 4
            child = " " * ind
            # The earlier quotes argued for the earlier action (a replacement term, or
            # that the ND was obsolete), so none of them supports the ACCEPT.
            drop = {"proposed_replacement_terms", "supported_by"}
            new_rows = []
            if "new_row" in d:
                for rep in o_review.get("proposed_replacement_terms") or []:
                    row = {
                        "term": {"id": rep["id"], "label": rep.get("label")},
                        "evidence_type": d["new_row"]["evidence_type"],
                        "original_reference_id": (o_review.get("supported_by") or [{}])[0].get(
                            "reference_id", "GO_REF:0000024"),
                        "qualifier": d["new_row"]["qualifier"],
                        "review": {
                            "summary": f"Inferred {rep.get('label')} for this gene product, "
                                       "proposed during the NO_DATA re-action pass.",
                            "action": "NEW",
                            "reason": folded_scalar(new_row_reason(
                                rep.get("label"), d["new_row"]["evidence_type"],
                                str(o_review.get("reason") or ""),
                                inherit=len(o_review.get("proposed_replacement_terms") or []) == 1)
                                + (f" {d['new_row']['note']}" if d["new_row"].get("note") else "")),
                        },
                    }
                    support = copy.deepcopy(o_review.get("supported_by") or [])
                    support += copy.deepcopy(d["new_row"].get("quotes") or [])
                    if support:
                        row["review"]["supported_by"] = support
                    new_rows.append(row)
            others = [b for b in parsed["existing_annotations"]
                      if b.get("evidence_type") != "ND" and (b.get("term") or {}).get("id")
                      and not any(m in str((b.get("review") or {}).get("summary")) for m in GENERATED_NEW_ROW)
                      and aspect_of(b["term"]["id"]) == aspect]
            if any(g.get("dark_aspect") in MATCHING_DARK[aspect] for g in biology):
                nd_case = "TRUE_GAP"
            elif new_rows or any(b.get("evidence_type") in INFERRED
                                 and (b.get("review") or {}).get("action") in RETAINED
                                 for b in others):
                nd_case = "INFERABLE"
            else:
                nd_case = None
            labels = ", ".join(r["term"]["label"] for r in new_rows) or None
            # A MODIFY summary argued for the replacement term, so it is always rewritten.
            rewrite = d.get("rewrite_summary", d["earlier_action"] == "MODIFY" or bool(
                SUMMARY_CONFLICT.search(str(o_review.get("summary") or ""))))
            replace = {
                "action": [f"{child}action: ACCEPT\n"],
                # ``reason`` replaces the generated text where its premise (all the
                # evidence is inferred or from other species) does not hold.
                "reason": folded("reason", d.get("reason") or reason_text(
                    aspect, d["earlier_action"], d.get("note"), labels, d.get("searched")), child),
            }
            if rewrite:
                replace["summary"] = folded("summary", summary_text(aspect), child)
            if d.get("quotes"):
                # The record of the literature search that the ACCEPT rests on.
                replace["supported_by"] = dump_quotes(d["quotes"], child, rt)
            if d.get("source_defects"):
                replace["source_defects"] = dump_section("source_defects", d["source_defects"], child, rt)
            out.append("".join(rewrite_review(block, drop, replace, nd_case)))
            additions.extend(new_rows)
        if additions:
            buf = io.StringIO()
            seq_pad = lines[starts[0]].index("-")
            rt.indent(mapping=2, sequence=seq_pad + 2, offset=seq_pad)
            rt.dump(additions, buf)
            rt.indent(mapping=2, sequence=2, offset=0)
            out.append("".join(line.rstrip() + "\n" for line in buf.getvalue().splitlines()))
        new_text = "".join(lines[:starts[0]]) + "".join(out) + "".join(lines[starts[-1]:])
        path.write_text(move_dangling_anchors(new_text, original))
    print(f"{len(by_file)} reviews processed")
    for line in core_function_report(decisions, aspect_of):
        print("CHECK", line)
    for p in problems:
        print("PROBLEM", p)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("prefixes", nargs="*", metavar="PREFIX",
                        help="apply only decisions whose gene starts with this (e.g. mouse/Krtap)")
    main(parser.parse_args().prefixes)
