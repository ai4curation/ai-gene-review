#!/usr/bin/env python3
"""Download every sequence and annotation this analysis uses into data/.

Nothing here is hardcoded: sequences, catalytic-site features and domain
positions are all pulled from UniProt / InterPro at run time and cached as
files, so a re-run with an empty data/ reproduces the inputs.
"""

from __future__ import annotations

import json
from urllib.parse import quote
import time
from pathlib import Path

import requests

DATA = Path(__file__).parent / "data"

# The Adineta ricciae locus XAT740_LOCUS2486..2500 region (contig CAJNOR010000087).
# Accessions resolved from UniProt by ORF name; see cluster_locus.py.
CLUSTER = {
    "A0A813RXU1": "XAT740_LOCUS2489",
    "A0A813S5F3": "XAT740_LOCUS2490",
    "A0A813S7I5": "XAT740_LOCUS2491",
    "A0A813S7H2": "XAT740_LOCUS2492",
    "A0A815HCD5": "XAT740_LOCUS2493",
    "A0A815H5U2": "XAT740_LOCUS2494",
    "A0A813S5L8": "XAT740_LOCUS2495",
}

# UniParc entry of the single-ORF (pentafunctional AROM-like) model of the same
# locus. Its UniProtKB accession A0A815HD89 was deleted from UniProtKB.
# Cross-species survey (check 5). Pfam domains of the seven pathway steps.
SURVEY_PFAM = [
    "PF00793",   # DAHP synthase, step 1
    "PF01761", "PF24621",            # DHQ synthase, step 2
    "PF01487",                        # type I DHQase, step 3
    "PF08501", "PF01488", "PF18317",  # shikimate dehydrogenase, step 4
    "PF01202",                        # shikimate kinase, step 5 (also threonine synthase!)
    "PF00275",                        # EPSP synthase, step 6
    "PF01264",                        # chorismate synthase, step 7
]
# PANTHER families of the pathway enzymes, for the second pass. Taken from the
# families the domain search's own hits fall in, excluding the threonine
# synthase family (PTHR43515), whose members carry PF01202 as a false friend.
SURVEY_PANTHER = [
    "PTHR21090",   # pentafunctional AROM
    "PTHR21089",   # the C-terminal half of the rotifer split model
    "PTHR21225",   # DAHP synthase, step 1
    "PTHR43622",   # 3-dehydroquinate synthase-like
    "PTHR21085",   # chorismate synthase, step 7
]

# Chorismate synthase entries to compare directly (D. carnosus, A. ricciae, E. coli).
# A0A814YPE7 is found only by the family pass: at 94 aa no Pfam model matches it.
SURVEY_SEQS = [
    "A0A815S5V5", "A0A815P1J2", "A0A815YX62", "A0A814YMA5", "A0A814YPE7", "A0A815HCD5",
]
# The two A. ricciae proteomes (same isolate, different assemblies) and D. carnosus.
PROTEOMES = ["UP000663828", "UP000663852", "UP000663829"]

AROM_UNIPARC = "UPI001A6B5B7F"
AROM_DELETED_ACC = "A0A815HD89"

# Characterised reference enzymes, one per shikimate-pathway step plus the
# branch-point enzymes. Catalytic residues are read from each entry's own
# UniProt feature table, not written out here.
REFERENCES = {
    # step 1 DAHP synthase
    "P0AB91": "ecoli_aroG_DAHPS",
    "P32449": "yeast_ARO4_DAHPS",
    # step 2 3-dehydroquinate synthase
    "P07639": "ecoli_aroB_DHQS",
    # step 3 3-dehydroquinate dehydratase (type I)
    "P05194": "ecoli_aroD_DHQase",
    # step 4 shikimate dehydrogenase
    "P15770": "ecoli_aroE_SDH",
    # step 5 shikimate kinase
    "P0A6D7": "ecoli_aroL_SK",
    "P0A6E1": "ecoli_aroK_SK",
    # step 6 EPSP synthase
    "P0A6D3": "ecoli_aroA_EPSPS",
    # step 7 chorismate synthase
    "P12008": "ecoli_aroC_CS",
    # fungal pentafunctional AROM (architecture comparator)
    "P08566": "yeast_ARO1_AROM",
    # branch point
    "P32178": "yeast_ARO7_chorismate_mutase",
    "P0AEJ2": "ecoli_entC_isochorismate_synthase",
    "P0A9J8": "ecoli_pheA_CM_PDT",
}


def get(url: str, **kw) -> requests.Response:
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=60, **kw)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(3 * (attempt + 1))
                continue
            r.raise_for_status()
        except requests.RequestException:
            if attempt == 4:
                raise
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"failed: {url}")


def save(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    print(f"  wrote {path.name} ({len(text)} bytes)")


def fetch_uniprot(acc: str) -> None:
    for fmt in ("fasta", "txt"):
        p = DATA / f"{acc}.{fmt}"
        if p.exists():
            continue
        save(p, get(f"https://rest.uniprot.org/uniprotkb/{acc}.{fmt}").text)
    p = DATA / f"{acc}.json"
    if not p.exists():
        save(p, get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").text)


def fetch_interpro(acc: str) -> None:
    p = DATA / f"{acc}.interpro.json"
    if p.exists():
        return
    rows = []
    for db in ("pfam", "interpro"):
        url = f"https://www.ebi.ac.uk/interpro/api/entry/{db}/protein/uniprot/{acc}"
        try:
            r = get(url)
        except Exception as exc:  # a protein with no match returns 204/404
            print(f"  {acc} {db}: {exc}")
            continue
        if not r.text.strip():
            continue
        for res in r.json().get("results", []):
            md = res["metadata"]
            locs = [
                (f["start"], f["end"])
                for prot in res["proteins"]
                for loc in prot["entry_protein_locations"]
                for f in loc["fragments"]
            ]
            rows.append(
                {
                    "db": db,
                    "accession": md["accession"],
                    "name": md["name"],
                    "type": md.get("type"),
                    "locations": locs,
                }
            )
    save(p, json.dumps(rows, indent=2))


def fetch_interpro_entry(entry_acc: str) -> None:
    """Cache one InterPro entry's metadata, including its InterPro2GO mapping."""
    p = DATA / f"{entry_acc}.entry.json"
    if p.exists():
        return
    md = get(f"https://www.ebi.ac.uk/interpro/api/entry/interpro/{entry_acc}").json()[
        "metadata"
    ]
    save(
        p,
        json.dumps(
            {
                "accession": md["accession"],
                "name": md["name"]["name"],
                "type": md["type"],
                "go_terms": [
                    {"id": g["identifier"], "name": g["name"]}
                    for g in (md.get("go_terms") or [])
                ],
                "member_databases": {
                    db: list(v.keys()) for db, v in (md.get("member_databases") or {}).items()
                },
            },
            indent=2,
        ),
    )


def main() -> None:
    DATA.mkdir(exist_ok=True)

    print("Adineta ricciae cluster proteins:")
    for acc in CLUSTER:
        fetch_uniprot(acc)
        fetch_interpro(acc)

    print("Single-ORF AROM-like model (UniParc):")
    p = DATA / f"{AROM_UNIPARC}.fasta"
    if not p.exists():
        save(p, get(f"https://rest.uniprot.org/uniparc/{AROM_UNIPARC}.fasta").text)
    p = DATA / f"{AROM_DELETED_ACC}.status.json"
    if not p.exists():
        save(p, get(f"https://rest.uniprot.org/uniprotkb/{AROM_DELETED_ACC}.json").text)
    # The deleted entry's archived flat files. The last version before deletion
    # carries the annotation state that the two live fragments replaced, so the
    # "what the split costs" question is answered against UniProt's own record
    # rather than inferred from InterPro entries alone.
    p = DATA / f"{AROM_DELETED_ACC}.unisave.txt"
    if not p.exists():
        save(p, get(f"https://rest.uniprot.org/unisave/{AROM_DELETED_ACC}?format=txt").text)

    print("Reference enzymes:")
    for acc in REFERENCES:
        fetch_uniprot(acc)
        fetch_interpro(acc)

    print("Bdelloid rotifer survey (AROM domains across taxon 44578):")
    # Search by DOMAIN, not by the AROM family signature. A split gene model
    # fails the full-length family model by construction, so a family search
    # would systematically miss exactly the fragments we are looking for.
    q = "(taxonomy_id:44578) AND (" + " OR ".join(f"xref:pfam-{d}" for d in SURVEY_PFAM) + ")"
    p = DATA / "bdelloidea-survey.json"
    if not p.exists():
        save(p, get(
            "https://rest.uniprot.org/uniprotkb/search?query=" + quote(q)
            + "&size=500&format=json&fields=accession,length,protein_name,xref_pfam,"
              "xref_panther,xref_pirsf,organism_name,xref_proteomes"
        ).text)
    # Second pass, by PANTHER FAMILY. The domain search above misses entries
    # too short for any Pfam model to match -- which is exactly the shortest
    # fragments. Neither query alone is complete; the union is the survey.
    q2 = "(taxonomy_id:44578) AND (" + " OR ".join(
        f"xref:panther-{fam}" for fam in SURVEY_PANTHER
    ) + ")"
    p = DATA / "bdelloidea-survey-family.json"
    if not p.exists():
        save(p, get(
            "https://rest.uniprot.org/uniprotkb/search?query=" + quote(q2)
            + "&size=500&format=json&fields=accession,length,protein_name,xref_pfam,"
              "xref_panther,xref_pirsf,organism_name,xref_proteomes"
        ).text)

    for acc in SURVEY_SEQS:
        p = DATA / f"{acc}.fasta"
        if not p.exists():
            save(p, get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta").text)
    for pid in PROTEOMES:
        p = DATA / f"{pid}.proteome.json"
        if not p.exists():
            save(p, get(f"https://rest.uniprot.org/proteomes/{pid}.json").text)
    print("InterPro entry metadata (for InterPro2GO mappings):")
    wanted = set()
    for acc in list(CLUSTER) + ["P08566", "P0A6D7"]:
        p = DATA / f"{acc}.interpro.json"
        if not p.exists():
            continue
        for d in json.loads(p.read_text()):
            if d["db"] == "interpro":
                wanted.add(d["accession"])
    for entry_acc in sorted(wanted):
        fetch_interpro_entry(entry_acc)

    print("done")


if __name__ == "__main__":
    main()
