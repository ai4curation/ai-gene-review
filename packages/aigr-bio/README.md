# aigr-bio

Small, tested readers and clients for protein, GO annotation and PANTHER data,
for scripts that would otherwise each write their own.

This package is developed in
[ai-gene-review](https://github.com/ai4curation/ai-gene-review) as a uv workspace
member (`packages/aigr-bio/`). It does not depend on `ai-gene-review`, and its only
dependencies are `requests` and `urllib3`.

It has one module so far:

| Module | What it does |
|---|---|
| `aigr_bio.http` | GET with per-host spacing and bounded retries; downloads that record their source |

## Use

```python
from pathlib import Path
from aigr_bio.http import PoliteClient

client = PoliteClient(min_intervals={"rest.uniprot.org": 0.5})
record = client.get_json("https://rest.uniprot.org/uniprotkb/P04637.json")
saved = client.download("https://rest.uniprot.org/uniprotkb/P04637.txt", Path("P04637.txt"))
print(saved.sha256, saved.headers.get("x-uniprot-release"))
```

- Statuses 429, 500, 502, 503 and 504, dropped connections and bodies that stop
  early are retried. Any other error status raises at once.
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
