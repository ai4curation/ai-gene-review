"""Frozen copies of curated files, for tests that need realistic input.

``tests/data/frozen_repo/`` mirrors the repository layout (``genes/``, ``modules/``,
``gocams/`` ...). Tests read these copies, never the live files, so that improving a
curated record cannot break a test of the code. See the README in that directory.
"""

from pathlib import Path

FROZEN_REPO = Path(__file__).resolve().parent / "data" / "frozen_repo"
