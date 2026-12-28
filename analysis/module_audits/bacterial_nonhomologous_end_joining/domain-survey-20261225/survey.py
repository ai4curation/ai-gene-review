"""Domain content of every leaf in the PTHR42705 and PTHR41251 PANTHER 19.0 trees.

Reads the leaf accessions from the retained tree exports in ../tree-evidence-20261107/,
fetches each UniProtKB entry's InterPro cross-references from the UniProt REST API,
and writes results.yaml beside this script. Nothing is hard-coded except the InterPro
entries that define each domain; an inactive (deleted) entry is reported as such.

Run: uv run python analysis/module_audits/bacterial_nonhomologous_end_joining/domain-survey-20261225/survey.py
"""

import datetime
import json
import pathlib
import urllib.request

import yaml

HERE = pathlib.Path(__file__).resolve().parent
TREES = HERE.parent / "tree-evidence-20261107"
DOMAINS = {
    "PTHR42705": {
        "polymerase (LigD POL)": ["IPR014145"],
        "ATP-dependent ligase": ["IPR012310", "IPR012309", "IPR014146"],
        "3-prime phosphoesterase (LigD PE)": ["IPR014144"],
    },
    "PTHR41251": {
        "Ku core (DNA_bd_Ku70/Ku80)": ["IPR006164"],
    },
}


def entry(accession: str) -> dict:
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


def main() -> None:
    out = {
        "retrieved": datetime.date.today().isoformat(),
        "source": "UniProt REST uniprotkb/<accession>.json, InterPro cross-references",
        "families": {},
    }
    for family, domains in DOMAINS.items():
        tree = json.loads((TREES / f"{family}-compact.json").read_text())
        rows = []
        for leaf, info in sorted(tree["leaves"].items()):
            data = entry(info["uniprot"])
            row = {
                "leaf": leaf,
                "accession": info["uniprot"],
                "organism": info["organism"],
                "subfamily": info["subfamily"],
            }
            if data.get("entryType") == "Inactive":
                row["status"] = "inactive: " + data.get("inactiveReason", {}).get("deletedReason", "unknown")
            else:
                interpro = {
                    x["id"] for x in data.get("uniProtKBCrossReferences", []) if x.get("database") == "InterPro"
                }
                row["length"] = data["sequence"]["length"]
                row["domains"] = {
                    name: any(i in interpro for i in ids) for name, ids in domains.items()
                }
            rows.append(row)
        live = [r for r in rows if "domains" in r]
        parts = [f"{family}: {len(live)} of {len(rows)} leaves have active UniProt entries"]
        for name in domains:
            absent = [r["accession"] for r in live if not r["domains"][name]]
            text = f"{name} in {len(live) - len(absent)} of {len(live)}"
            if absent:
                text += " (absent from " + ", ".join(absent) + ")"
            parts.append(text)
        summary = "; ".join(parts) + "."
        out["families"][family] = {"summary": summary, "domain_definitions": domains, "leaves": rows}
    (HERE / "results.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=10000))


if __name__ == "__main__":
    main()
