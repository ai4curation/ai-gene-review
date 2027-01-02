# aigr-bio

Small, tested readers and clients for protein, GO annotation and PANTHER data,
for scripts that would otherwise each write their own.

This package is developed in
[ai-gene-review](https://github.com/ai4curation/ai-gene-review) as a uv workspace
member (`packages/aigr-bio/`). It does not depend on `ai-gene-review`, only on
`biopython`, `requests` and `urllib3`.

| Module | What it does |
|---|---|
| `aigr_bio.http` | GET with per-host spacing and bounded retries; downloads that record their source |
| `aigr_bio.uniprot` | Read UniProt flat files; fetch entries and isoforms, one or many |

## UniProt records

```python
from aigr_bio import uniprot

record = uniprot.read("SYP121-uniprot.txt")      # a saved flat file
record = uniprot.fetch("Q9ZSD4")                 # from UniProt
records = uniprot.fetch_many(["Q9ZSD4", "P04637-2"])

record.sequence, record.sequence_version, record.release
record.gene_names, record.ec_numbers, record.xrefs("PANTHER")
for site in record.features("MOD_RES"):
    print(site.start, record.residues(site), site.note)
```

- `features()` gives only what UniProt places on the record's own sequence. Some
  records also place features on another isoform, in that isoform's numbering: ask
  for those with `features("MOD_RES", isoform="Q9ZSD4-2")`.
- A position UniProt does not know (`?`) is `None`. `exact` is false for that and for
  positions marked `<`, `>` or `?`.
- A merged, demerged, deleted or unknown accession raises `NoEntry`, which names the
  entries UniProt gives instead. It does not follow them. The same goes for isoform 1
  of an entry that lists no isoforms: ask for the entry. `fetch_many` raises
  `MissingEntries`, which also holds the records it did find.
- A file that is empty, cut off or does not match its own checksum raises
  `ValueError`.

## Web requests

```python
from pathlib import Path
from aigr_bio.http import PoliteClient

client = PoliteClient(min_intervals={"rest.uniprot.org": 0.5})
record = client.get_json("https://rest.uniprot.org/uniprotkb/P04637.json")
saved = client.download("https://rest.uniprot.org/uniprotkb/P04637.txt", Path("P04637.txt"))
print(saved.sha256, saved.headers.get("x-uniprot-release"))
```

- Requests to one host start at least 0.1 s apart, over every client and thread in the
  process. `min_intervals` changes that for a host.
- Statuses 408, 429, 500, 502, 503 and 504, dropped connections and bodies that are cut
  short or damaged are retried. Any other error status raises at once, and so does a
  host name that is not found or a certificate that is not valid.
- A `Retry-After` longer than `max_wait` (300 s) raises `RetryLater` instead of
  stalling the script.
- `download` writes `P04637.txt.source.json` beside the file, with the URL,
  checksum, size, time and release headers. A later call reuses the file only if
  that record names the same URL and size; otherwise it raises `CacheMismatch`.

## Develop

From the repository root:

```bash
uv run pytest packages/aigr-bio/tests
just test-aigr-bio-isolated   # built wheel, empty environment, Python 3.10 and 3.12
```

Releases are tagged `aigr-bio-vX.Y.Z`. The package is not on PyPI yet.
