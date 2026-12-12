"""Identity probes to ExposureProbe records: does a model name the protein from its sequence?

The exposure measure asks whether a predictor can identify a protein, or its
family, from the bare sequence. If it can, a sequence-only score may come
from recalling the named protein's public annotations, not from reading
function off the sequence. Probes are run outside the package (for example
``peptalk annotate --task function --context blind --shuffle-control``) and
converted here into ExposureProbe records, which ``aigr-benchmark measure
--probes`` summarises per item.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from pathlib import Path

from aigr_benchmark.importers.peptalk import answer_of
from aigr_benchmark.predictions import fasta_id

#: Name tokens too generic to show family recognition.
STOP_TOKENS = frozenset(
    {"protein", "subunit", "family", "domain", "containing", "putative", "probable",
     "uncharacterized", "like", "of", "the", "and", "a", "an", "factor", "type", "chain",
     "isoform", "member", "homolog"}
)
TASK = "function"


def name_tokens(name: str) -> set[str]:
    """Informative lower-case tokens of a protein name.

    >>> sorted(name_tokens("14-3-3 protein beta/alpha"))
    ['14-3-3', 'alpha', 'beta']
    """
    return {
        t for t in re.split(r"[\s/,;()\[\]]+", name.lower()) if len(t) > 1 and t not in STOP_TOKENS
    }


def identity_recall(answer: str | None, item: dict) -> str:
    """EXACT (UniProt name or gene symbol in the answer), FAMILY (a shared name token), or NONE.

    >>> item = {"protein_name": "14-3-3 protein beta/alpha", "gene_symbol": "YWHAB"}
    >>> identity_recall("14-3-3 protein beta/alpha (YWHAB)", item), identity_recall("14-3-3 family protein", item)
    ('EXACT', 'FAMILY')
    >>> identity_recall("Uncharacterized protein", item), identity_recall(None, item)
    ('NONE', 'NONE')
    """
    if not answer:
        return "NONE"
    text = answer.lower()
    name = (item.get("protein_name") or "").lower()
    gene = (item.get("gene_symbol") or "").lower()
    if (name and name in text) or (
        len(gene) > 2 and re.search(rf"\b{re.escape(gene)}\b", text)
    ):
        return "EXACT"
    return "FAMILY" if name_tokens(answer) & name_tokens(item.get("protein_name") or "") else "NONE"


def peptalk_function_probes(
    benchmark: dict,
    records: Iterable[tuple[Path, dict]],
    id_map: dict[str, str] | None = None,
) -> list[dict]:
    """ExposureProbe records from ``peptalk annotate --task function`` JSONL records.

    Records are matched to items by the exported FASTA id, or by ``id_map``
    (probe sequence id to item id) when the probe used opaque ids. peptalk's
    ``real`` and ``shuffled`` conditions become sequence controls, and the
    peptalk context names the spec condition.
    """
    items = {i["id"]: i for i in benchmark["items"]}
    by_fasta = {fasta_id(i): i["id"] for i in benchmark["items"] if i.get("entry_name")}
    conditions = {c["context"]: c["name"] for c in benchmark["spec"].get("conditions") or []}
    out = []
    for path, record in records:
        if record.get("task") != TASK:
            continue
        item_id = (id_map or {}).get(record["id"]) or by_fasta.get(record["id"])
        if item_id is None:
            raise ValueError(f"{path}: probe id {record['id']!r} matches no item")
        answer = answer_of(record)
        context = (record.get("context") or "blind").upper()
        probe = {
            "item_id": item_id,
            "predictor": f"peptalk:{record['model']}",
            "model": record.get("model"),
            "effort": record.get("effort"),
            "condition": conditions.get(context, context.lower()),
            "context": context,
            "sequence_control": "SHUFFLED" if record.get("condition") == "shuffled" else "NATIVE",
            "answered_name": answer.get("protein_name"),
            "answered_family": answer.get("family"),
            "recognised": answer.get("recognised"),
            "identity_recall": identity_recall(answer.get("protein_name"), items[item_id]),
            "cost_usd": record.get("cost_usd"),
            "prediction_date": (record.get("started_at") or "")[:10] or None,
            "provenance": f"{path.name} uid {record.get('uid')}",
        }
        out.append({k: v for k, v in probe.items() if v is not None})
    return out
