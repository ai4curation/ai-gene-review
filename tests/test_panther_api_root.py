"""Scripts that call the PANTHER API outside the package follow PANTHER_API_ROOT."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from ai_gene_review.etl.panther_families import PANTHER_API_ROOT

REPO = Path(__file__).resolve().parent.parent
MARKER = "keep in step with ai_gene_review.etl.panther_families.PANTHER_API_ROOT"


def marked_files() -> list[Path]:
    """Tracked files carrying the marker comment (standalone scripts that cannot import)."""
    out = subprocess.run(
        [
            "git",
            "grep",
            "-l",
            "-F",
            MARKER,
            "--",
            "*.py",
            f":!{Path(__file__).relative_to(REPO)}",
        ],
        cwd=REPO,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [REPO / line for line in out.splitlines()]


def test_marked_scripts_use_the_pinned_api_host() -> None:
    """A bump that moves PANTHER_API_ROOT must move these scripts too."""
    files = marked_files()
    assert len(files) == 9  # the shared scripts switched to the archive host in #9361
    host = urlparse(PANTHER_API_ROOT).netloc
    for path in files:
        hosts = set(
            re.findall(r"https?://([\w.]+)/services/oai/pantherdb", path.read_text())
        )
        assert hosts == {host}, path
