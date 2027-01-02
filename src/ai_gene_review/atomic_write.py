"""Write a cache file so that another process never reads it half-written."""

import os
import tempfile
from pathlib import Path


def replace_file(path: Path, data: str | bytes) -> None:
    """Write *data* beside *path*, then move it into place in one step.

    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = Path(folder) / "P12345.seq"
    ...     replace_file(target, "MKT")
    ...     replace_file(target, b"MKV")
    ...     target.read_text(), len(list(Path(folder).iterdir()))
    ('MKV', 1)
    """
    payload = data.encode("utf-8") if isinstance(data, str) else data
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".tmp-", delete=False) as handle:
        handle.write(payload)
    os.chmod(handle.name, 0o644)  # temporary files are private by default
    os.replace(handle.name, path)
