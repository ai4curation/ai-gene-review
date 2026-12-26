"""Is the H. volcanii HMG-CoA synthase gene clustered with an acetoacetyl-CoA thiolase and
a DUF35/ChsH2-like (Pfam PF01796) scaffold protein, as in the archaeal thiolase-DUF35-HMGCS
complex (PMID:29531083)?

For each organism the script
  1. finds the HMG-CoA synthase (EC 2.3.3.10) and its ordered locus number,
  2. lists the UniProt entries whose ordered locus number is within +/- 4 of it, and
  3. separately lists every PF01796 (DUF35/ChsH2 OB-fold) protein and every thiolase-fold
     acetyl-CoA C-acetyltransferase (PF00108) in the proteome, with their locus numbers,
so that co-location can be judged from the output rather than asserted.

Run:  python gene_neighbourhood.py
Locus adjacency is a proxy for genomic adjacency: UniProt does not serve coordinates here, so
a gene whose locus tag is out of order would be missed. Nothing is hardcoded about the answer.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
import urllib.request

ORGANISMS = [
    (309800, "HVO", "Haloferax volcanii DS2"),
    (273057, "SSO", "Saccharolobus solfataricus P2"),
    (243232, "MJ", "Methanocaldococcus jannaschii"),
]
FIELDS = "accession,gene_names,protein_name,length,xref_pfam"


def query(q: str) -> list[dict]:
    url = "https://rest.uniprot.org/uniprotkb/search?" + urllib.parse.urlencode(
        {"query": q, "fields": FIELDS, "format": "json", "size": 500}
    )
    with urllib.request.urlopen(url, timeout=120) as fh:
        return json.load(fh)["results"]


def locus(rec: dict, prefix: str) -> int | None:
    for gene in rec.get("genes", []):
        for name in gene.get("orderedLocusNames", []) + gene.get("orfNames", []):
            m = re.fullmatch(rf"{prefix}_?(\d+)[A-Za-z]?", name.get("value", ""))
            if m:
                return int(m.group(1))
    return None


def describe(rec: dict, prefix: str) -> str:
    names = []
    for gene in rec.get("genes", []):
        names += [n["value"] for n in gene.get("orderedLocusNames", [])]
        if gene.get("geneName"):
            names.append(gene["geneName"]["value"])
    desc = rec.get("proteinDescription", {})
    name = (desc.get("recommendedName") or desc.get("submissionNames", [{}])[0] or {}).get(
        "fullName", {}
    ).get("value", "?")
    pfam = sorted(
        x["id"] for x in rec.get("uniProtKBCrossReferences", []) if x["database"] == "Pfam"
    )
    return (
        f"{rec['primaryAccession']} ({', '.join(names) or '-'}; "
        f"locus {locus(rec, prefix)}) {name} [{', '.join(pfam) or 'no Pfam'}]"
    )


def main() -> int:
    for taxid, prefix, label in ORGANISMS:
        print(f"## {label} (taxon {taxid}, locus prefix {prefix})\n")
        synthases = query(f"organism_id:{taxid} AND ec:2.3.3.10")
        for s in synthases:
            n = locus(s, prefix)
            print(f"HMG-CoA synthase: {describe(s, prefix)}")
            if n is None:
                print("  (no ordered locus number; neighbourhood not resolvable)\n")
                continue
            print(f"  Entries with locus number within +/-4 of {n}:")
            for i in range(n - 4, n + 5):
                seen: set[str] = set()
                for rec in query(f"organism_id:{taxid} AND gene:{prefix}_{i:04d}") + query(
                    f"organism_id:{taxid} AND gene:{prefix}{i:04d}"
                ):
                    acc = rec["primaryAccession"]
                    if locus(rec, prefix) == i and acc not in seen:
                        seen.add(acc)
                        print(f"    {describe(rec, prefix)}")
            print()
        print("  PF01796 (DUF35 / ChsH2 OB-fold) proteins in this proteome:")
        for rec in sorted(
            query(f"organism_id:{taxid} AND xref:pfam-PF01796"),
            key=lambda r: locus(r, prefix) or 0,
        ):
            print(f"    {describe(rec, prefix)}")
        print("  PF00108 (thiolase N-terminal) proteins in this proteome:")
        for rec in sorted(
            query(f"organism_id:{taxid} AND xref:pfam-PF00108"),
            key=lambda r: locus(r, prefix) or 0,
        ):
            print(f"    {describe(rec, prefix)}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
