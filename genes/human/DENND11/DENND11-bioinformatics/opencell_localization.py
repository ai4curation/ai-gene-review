#!/usr/bin/env python3
"""Query OpenCell and Human Protein Atlas public APIs for human DENND11 (ENSG00000257093)."""

import json
import urllib.request

ENSG = "ENSG00000257093"
SYMBOL = "DENND11"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    print(f"=== OpenCell ({SYMBOL}) ===")
    try:
        oc = fetch_json(f"https://opencell.czbiohub.org/api/proteins?search={SYMBOL}")
        print(json.dumps(oc, indent=2)[:1500])
    except Exception as exc:
        print(f"OpenCell error: {exc}")

    print(f"\n=== Human Protein Atlas ({ENSG}) ===")
    try:
        hpa = fetch_json(f"https://www.proteinatlas.org/{ENSG}.json")
        keys = [k for k in hpa if "subcell" in k.lower() or "rna" in k.lower() or "gene" in k.lower()]
        for k in sorted(keys):
            val = hpa[k]
            if isinstance(val, (str, int, float, list, dict)) and len(json.dumps(val)) < 600:
                print(f"  {k}: {json.dumps(val)}")
    except Exception as exc:
        print(f"HPA error: {exc}")


if __name__ == "__main__":
    main()
