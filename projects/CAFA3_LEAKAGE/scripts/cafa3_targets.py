"""Extract the CAFA3 MFO no-knowledge targets and map them to UniProtKB.

Reads the CAFA3 supplementary archive (figshare 8135393 v3), the same files
RawSci-Bench's ``w8-cafa3-mfo-nk`` card pins by SHA-256, and writes:

- ``cafa3-mfo-nk-targets.fasta``: the 454 target sequences, CAFA3 headers.
- ``cafa3-mfo-nk-groundtruth.tsv``: CAFA3's leaf-only MFO ground truth for them.
- ``cafa3-mfo-nk-proteins.yaml``: one record per target, with the UniProtKB
  accession found by exact sequence match (UniParc) within the target taxon.
- ``cafa3-mfo-nk-sources.yaml``: provenance and checksums.

Usage::

    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_targets.py main \
        .cache/benchmark/cafa3/supplementary_data.tar.gz projects/CAFA3_LEAKAGE/data
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_targets.py resolve \
        projects/CAFA3_LEAKAGE/data .cache/benchmark/cafa3/goa_uniprot_all.172.filtered.gaf.gz
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_targets.py verify-card \
        .cache/benchmark/cafa3/supplementary_data.tar.gz projects/CAFA3_LEAKAGE/data/rawsci-bench/card.json \
        .cache/benchmark/cafa3/go_cafa3.obo projects/CAFA3_LEAKAGE/data
"""

from __future__ import annotations

import hashlib
import io
import re
import tarfile
import time
from datetime import date
from pathlib import Path

import requests
import typer
import yaml

FIGSHARE_URL = "https://ndownloader.figshare.com/files/17519846"
UNIPARC = "https://rest.uniprot.org/uniparc/search"
UNIPROTKB = "https://rest.uniprot.org/uniprotkb/stream"
LIST = "benchmark20171115/lists/mfo_all_type1.txt"
TRUTH = "benchmark20171115/groundtruth/leafonly_MFO.txt"
README = "benchmark20171115/00README.txt"

app = typer.Typer(add_completion=False)


def sha256_bytes(data: bytes) -> str:
    """Hex SHA-256 of bytes.

    >>> sha256_bytes(b"")[:8]
    'e3b0c442'
    """
    return hashlib.sha256(data).hexdigest()


def target_taxon(target_id: str) -> str:
    """NCBI taxon encoded in a CAFA3 target id (T + taxon + 7 digits).

    >>> target_taxon("T96060000001")
    '9606'
    >>> target_taxon("T2432320000224")
    '243232'
    """
    match = re.fullmatch(r"T(\d+)\d{7}", target_id)
    if not match:
        raise ValueError(f"not a CAFA3 target id: {target_id}")
    return match.group(1)


def parse_fasta(text: str) -> dict[str, tuple[str, str]]:
    """CAFA3 target FASTA -> {target id: (source id, sequence)}.

    >>> parse_fasta(">T1 X_HUMAN\\nMA\\nK\\n")
    {'T1': ('X_HUMAN', 'MAK')}
    """
    records: dict[str, tuple[str, str]] = {}
    current = None
    for line in text.splitlines():
        if line.startswith(">"):
            fields = line[1:].split()
            current = fields[0]
            records[current] = (fields[1] if len(fields) > 1 else "", "")
        elif current:
            source, seq = records[current]
            records[current] = (source, seq + line.strip())
    return records


def member(tar: tarfile.TarFile, name: str) -> bytes:
    handle = tar.extractfile(name)
    assert handle is not None, name
    return handle.read()


def uniparc_accessions(sequence: str, taxon: str) -> list[dict[str, str]]:
    """UniProtKB entries of ``taxon`` (or a descendant) whose UniParc record has this exact sequence."""
    md5 = hashlib.md5(sequence.encode()).hexdigest().upper()
    response = requests.get(
        UNIPARC,
        params={"query": f"checksum:{md5}", "fields": "upi,accession", "format": "tsv"},
        timeout=60,
    )
    response.raise_for_status()
    accessions = set()
    for line in response.text.splitlines()[1:]:
        upi, accs = line.split("\t")
        for acc in accs.split("; "):
            acc = acc.split(".")[0]
            if acc and "-" not in acc:
                accessions.add(acc)
    if not accessions:
        return []
    found: list[dict[str, str]] = []
    ordered = sorted(accessions)
    for start in range(0, len(ordered), 100):
        chunk = ordered[start : start + 100]
        query = f"({' OR '.join(f'accession:{a}' for a in chunk)}) AND taxonomy_id:{taxon}"
        response = requests.get(
            UNIPROTKB,
            params={
                "query": query,
                "fields": "accession,id,reviewed,organism_id,sequence",
                "format": "tsv",
            },
            timeout=120,
        )
        response.raise_for_status()
        lines = response.text.splitlines()
        header = lines[0].split("\t")
        found += [dict(zip(header, line.split("\t"))) for line in lines[1:] if line]
    return found


def choose(candidates: list[dict[str, str]], source_id: str, sequence: str) -> tuple[str | None, str]:
    """Pick one accession: entry name match, then reviewed and identical current sequence."""
    if not candidates:
        return None, "no UniProtKB entry in the target taxon carries this sequence in UniParc"
    by_name = [c for c in candidates if c["Entry Name"] == source_id]
    if len(by_name) == 1:
        return by_name[0]["Entry"], "UniParc sequence match; entry name matches the CAFA3 header"
    same = [c for c in candidates if c["Sequence"] == sequence]
    reviewed = [c for c in same if c["Reviewed"] == "reviewed"] or same
    if len(reviewed) == 1:
        return reviewed[0]["Entry"], "UniParc sequence match; unique entry with the identical current sequence"
    if not same and len(candidates) == 1:
        return candidates[0]["Entry"], "UniParc sequence match; current sequence differs (sequence updated since 2016)"
    names = ", ".join(sorted(c["Entry"] for c in candidates))
    return None, f"ambiguous: {names}"


@app.command()
def main(archive: Path, out: Path) -> None:
    """Extract the 454 targets from the figshare archive and map them to UniProtKB."""
    out.mkdir(parents=True, exist_ok=True)
    outer = tarfile.open(archive)
    inner_bench = tarfile.open(
        fileobj=io.BytesIO(member(outer, "supplementary_data/cafa3/benchmark20171115.tar"))
    )
    inner_targets = tarfile.open(
        fileobj=io.BytesIO(member(outer, "supplementary_data/cafa3/CAFA3_targets.tgz"))
    )
    listing = member(inner_bench, LIST)
    truth = member(inner_bench, TRUTH)
    readme = member(inner_bench, README)
    ids = [line.strip() for line in listing.decode().splitlines() if line.strip()]
    taxa = sorted({target_taxon(i) for i in ids})
    sequences: dict[str, tuple[str, str]] = {}
    fasta_hashes = {}
    for taxon in taxa:
        name = f"Target files/target.{taxon}.fasta"
        data = member(inner_targets, name)
        fasta_hashes[name] = sha256_bytes(data)
        sequences.update(parse_fasta(data.decode()))
    wanted = set(ids)
    truth_rows = [
        line.split("\t")
        for line in truth.decode().splitlines()
        if line.split("\t")[0] in wanted
    ]
    terms: dict[str, list[str]] = {}
    for target, term in truth_rows:
        terms.setdefault(target, []).append(term)

    fasta_lines = []
    proteins = []
    for target in sorted(ids):
        source_id, sequence = sequences[target]
        fasta_lines += [f">{target} {source_id}", sequence]
        candidates = uniparc_accessions(sequence, target_taxon(target))
        accession, how = choose(candidates, source_id, sequence)
        proteins.append(
            {
                "cafa3_id": target,
                "cafa3_source_id": source_id,
                "taxon": target_taxon(target),
                "length": len(sequence),
                "accession": accession,
                "mapping": how,
                # CAFA3 repeats a DROME row once per FlyBase polypeptide of the gene; keep each term once.
                "groundtruth_leaf_terms": sorted(set(terms.get(target, []))),
                "groundtruth_duplicate_rows": len(terms.get(target, [])) - len(set(terms.get(target, []))),
            }
        )
        time.sleep(0.1)
    (out / "cafa3-mfo-nk-targets.fasta").write_text("\n".join(fasta_lines) + "\n")
    (out / "cafa3-mfo-nk-groundtruth.tsv").write_text(
        "".join(f"{t}\t{g}\n" for t, g in sorted(truth_rows))
    )
    (out / "cafa3-mfo-nk-proteins.yaml").write_text(
        yaml.safe_dump({"proteins": proteins}, sort_keys=False, width=120)
    )
    sources = {
        "retrieved": date.today().isoformat(),
        "archive": {
            "url": FIGSHARE_URL,
            "figshare_article": "https://figshare.com/articles/dataset/Supplementary_data/8135393/3",
            "sha256": sha256_bytes(archive.read_bytes()),
        },
        "members": {
            README: sha256_bytes(readme),
            LIST: sha256_bytes(listing),
            TRUTH: sha256_bytes(truth),
            **fasta_hashes,
        },
        "derived": {
            name: sha256_bytes((out / name).read_bytes())
            for name in (
                "cafa3-mfo-nk-targets.fasta",
                "cafa3-mfo-nk-groundtruth.tsv",
            )
        },
    }
    (out / "cafa3-mfo-nk-sources.yaml").write_text(yaml.safe_dump(sources, sort_keys=False))
    mapped = sum(1 for p in proteins if p["accession"])
    typer.echo(f"{len(ids)} targets, {len(truth_rows)} ground-truth rows, {mapped} mapped to UniProtKB")


def uniparc_any(sequence: str) -> list[str]:
    """Every UniProtKB accession (active or not) UniParc records for this exact sequence."""
    md5 = hashlib.md5(sequence.encode()).hexdigest().upper()
    response = requests.get(
        UNIPARC,
        params={"query": f"checksum:{md5}", "fields": "upi,accession", "format": "tsv"},
        timeout=60,
    )
    response.raise_for_status()
    return sorted(
        {
            acc.split(".")[0]
            for line in response.text.splitlines()[1:]
            for acc in line.split("\t")[1].split("; ")
            if acc and "-" not in acc
        }
    )


#: RawSci-Bench card path -> member of the figshare archive (outer tarball or benchmark tar).
CARD_FILES = {
    "source/00README.txt": ("bench", README),
    "source/leafonly_MFO.txt": ("bench", TRUTH),
    "source/mfo_all_type1.txt": ("bench", LIST),
    "source/mfo_all_type2.txt": ("bench", "benchmark20171115/lists/mfo_all_type2.txt"),
    "source/archive-license.txt": ("outer", "supplementary_data/00README.txt"),
    "source/mfo_all_type1_mode1_all_fmax_sheet.csv": (
        "outer",
        "supplementary_data/cafa3/sheets/mfo_all_type1_mode1_all_fmax_sheet.csv",
    ),
}


@app.command()
def verify_card(archive: Path, card: Path, obo: Path, out: Path) -> None:
    """Compare the archive files (and go_cafa3.obo) with the SHA-256 values in RawSci-Bench's card.

    Records every comparison in ``cafa3-mfo-nk-sources.yaml`` under ``card_comparison``
    and fails if any differs. Card files derived by RawSci-Bench (the target FASTA,
    ancestors, naive predictions, scorer code) have no archive counterpart and are
    listed as not compared.
    """
    import json

    pinned = {f["path"]: f["sha256"] for f in json.loads(card.read_text())["source"]["files"]}
    outer = tarfile.open(archive)
    bench = tarfile.open(fileobj=io.BytesIO(member(outer, "supplementary_data/cafa3/benchmark20171115.tar")))
    compared = {}
    for card_path, (where, name) in CARD_FILES.items():
        digest = sha256_bytes(member(outer if where == "outer" else bench, name))
        compared[card_path] = {"archive_member": name, "sha256": digest, "matches_card": digest == pinned[card_path]}
    obo_digest = sha256_bytes(obo.read_bytes())
    compared["source/upstream/precrec/go_cafa3.obo"] = {
        "archive_member": f"CAFA_assessment_tool precrec/go_cafa3.obo ({obo.name})",
        "sha256": obo_digest,
        "matches_card": obo_digest == pinned["source/upstream/precrec/go_cafa3.obo"],
    }
    path = out / "cafa3-mfo-nk-sources.yaml"
    sources = yaml.safe_load(path.read_text())
    sources["card_comparison"] = {
        "card": "projects/CAFA3_LEAKAGE/data/rawsci-bench/card.json",
        "compared": compared,
        "not_compared": sorted(set(pinned) - set(compared)),
    }
    path.write_text(yaml.safe_dump(sources, sort_keys=False))
    bad = [k for k, v in compared.items() if not v["matches_card"]]
    if bad:
        raise typer.Exit(f"differ from the card: {bad}")
    typer.echo(f"{len(compared)} files match the card; {len(pinned) - len(compared)} not compared")


@app.command()
def resolve(out: Path, t1_gaf: Path) -> None:
    """Settle unmapped and ambiguous targets against the CAFA3-era (t1) UniProt-GOA file.

    The accession kept is the one carrying a t1 experimental MF row; this
    covers entries since deleted from UniProtKB (found through inactive UniParc
    cross-references) and identical-sequence duplicates (FlyBase TrEMBL pairs).
    """
    import gzip

    path = out / "cafa3-mfo-nk-proteins.yaml"
    proteins = yaml.safe_load(path.read_text())["proteins"]
    sequences = {k: v[1] for k, v in parse_fasta((out / "cafa3-mfo-nk-targets.fasta").read_text()).items()}
    open_cases = {p["cafa3_id"]: p for p in proteins if not p["accession"]}
    candidates = {
        cid: (
            [a.strip() for a in p["mapping"].split(":", 1)[1].split(",")]
            if p["mapping"].startswith("ambiguous")
            else uniparc_any(sequences[cid])
        )
        for cid, p in open_cases.items()
    }
    # Candida (CGD) targets are named by assembly-22 ids (C5_00200C_A), which GOA
    # lists as CAALFM synonyms (CAALFM_C500200CA); a sequence revised since 2016
    # breaks the UniParc match, so fall back to the synonym.
    synonyms = {
        cid: "CAALFM_C{}{}{}".format(*m.groups())
        for cid, p in open_cases.items()
        if (m := re.fullmatch(r"C(\w)_(\d+\w)_(\w)", p["cafa3_source_id"]))
    }
    wanted = {a for accs in candidates.values() for a in accs}
    annotated: dict[str, set[str]] = {}
    by_synonym: dict[str, set[str]] = {}
    experimental = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "TAS", "IC"}
    with gzip.open(t1_gaf, "rt") as handle:
        for line in handle:
            f = line.split("\t")
            if len(f) <= 10 or f[8] != "F" or f[6] not in experimental:
                continue
            if f[1] in wanted:
                annotated.setdefault(f[1], set()).add(f[4])
            for cid, synonym in synonyms.items():
                if synonym in f[10].split("|"):
                    by_synonym.setdefault(cid, set()).add(f[1])
                    annotated.setdefault(f[1], set()).add(f[4])
    for cid, accs in by_synonym.items():
        candidates[cid] = sorted(set(candidates[cid]) | accs)
    for cid, p in open_cases.items():
        leaf = set(p["groundtruth_leaf_terms"])
        hits = [a for a in candidates[cid] if annotated.get(a, set()) & leaf]
        if len(hits) == 1:
            p["accession"] = hits[0]
            p["mapping"] = (
                f"{p['mapping']}; resolved to {hits[0]}, the candidate with a ground-truth term as an "
                "experimental MF row in UniProt-GOA 172"
            )
        else:
            p["mapping"] = f"{p['mapping']}; unresolved against UniProt-GOA 172 (candidates {candidates[cid]}, hits {hits})"
    path.write_text(yaml.safe_dump({"proteins": proteins}, sort_keys=False, width=120))
    typer.echo(f"{sum(1 for p in proteins if p['accession'])} of {len(proteins)} mapped")


if __name__ == "__main__":
    app()
