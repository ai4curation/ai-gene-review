"""Family and gene-context checks for PP_3530 (Q88H35) behind the allantoicase call.

Usage: uv run python family_context_checks.py
Queries rest.uniprot.org live (KT2440 = organism_id 160488, reference proteome
UP000000556). For each family model it lists the KT2440 proteins that carry it,
and it checks E. coli AllE (P75713) and AllC (P77425) as references. Models that
should hit (positive controls) are listed with the absence checks so an empty
result can be told apart from a broken query.
"""
import urllib.parse
import urllib.request

UNIPROT = "https://rest.uniprot.org/uniprotkb"
TAXON = "160488"


def search(query: str, fields: str) -> list[list[str]]:
    url = f"{UNIPROT}/search?" + urllib.parse.urlencode(
        {"query": query, "fields": fields, "format": "tsv", "size": 500}
    )
    with urllib.request.urlopen(url, timeout=120) as fh:
        rows = fh.read().decode().splitlines()
    return [r.split("\t") for r in rows[1:] if r.strip()]


def entry(acc: str, fields: str) -> list[str]:
    rows = search(f"accession:{acc}", fields)
    return rows[0] if rows else []


def main() -> None:
    print("## KT2440 proteins carrying each family model")
    print("model\tdatabase\trole\tKT2440 hits")
    checks = [
        ("NF040771", "ncbifam", "UGLYAH2 allantoicase (positive control: PP_3530)"),
        ("TIGR03214", "ncbifam", "ura-cupin (S)-ureidoglycine aminohydrolase family"),
        ("TIGR03176", "ncbifam", "AllC allantoate deiminase (absence check)"),
        ("NF006768", "ncbifam", "allC allantoate deiminase (absence check)"),
        ("NF006769", "ncbifam", "PRK09290 allantoate amidohydrolase, broad"),
        ("IPR005164", "interpro", "classical allantoicase (absence check)"),
        ("IPR017593", "interpro", "AllB-type allantoinase (absence check)"),
        ("IPR017625", "interpro", "PuuE allantoinase (positive control: PP_4286)"),
        ("IPR007247", "interpro", "ureidoglycolate lyase (positive control: PP_4288)"),
    ]
    for model, db, role in checks:
        rows = search(f"organism_id:{TAXON} AND xref:{db}-{model}", "accession,gene_oln")
        hits = ",".join(f"{r[0]}({r[1]})" for r in rows) or "none"
        print(f"{model}\t{db}\t{role}\t{hits}")

    print("\n## Reference E. coli proteins")
    for acc in ("P75713", "P77425", "Q88H35", "Q88FQ3", "Q88Q81"):
        row = entry(acc, "accession,gene_oln,xref_ncbifam,xref_panther")
        print("\t".join(row))

    print("\n## PP_3530 genomic neighbourhood (PP_3526-PP_3534)")
    for n in range(3526, 3535):
        rows = search(f"organism_id:{TAXON} AND gene:PP_{n}", "gene_oln,protein_name")
        for r in rows:
            if r[0].split()[0] == f"PP_{n}" or f"PP_{n}" in r[0].split():
                print("\t".join(r))


if __name__ == "__main__":
    main()
