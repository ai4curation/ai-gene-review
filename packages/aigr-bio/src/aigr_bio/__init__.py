"""Small, tested readers and clients for protein, GO annotation and PANTHER data.

Import the part you need (``from aigr_bio import http``); importing the package
itself loads none of them.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("aigr-bio")
except PackageNotFoundError:  # running from a source tree that was never installed
    __version__ = "0.0.0"
