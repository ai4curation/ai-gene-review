"""YAML loading that records where each mapping key and value starts.

Kept free of other ``ai_gene_review`` imports so that both the validators and
the tools can use it without importing each other.
"""

from __future__ import annotations

from typing import Any, Dict, Iterator, Tuple

import yaml


class MarkedDict(dict):
    """A mapping that remembers where each key and value starts (0-based line, column)."""

    key_marks: Dict[Any, Tuple[int, int]]
    value_marks: Dict[Any, Tuple[int, int]]


class _MarkedLoader(yaml.CSafeLoader):
    """The libyaml safe loader, building ``MarkedDict`` mappings."""


def _construct_marked(
    loader: _MarkedLoader, node: yaml.MappingNode
) -> Iterator[MarkedDict]:
    data = MarkedDict()
    yield data
    data.update(loader.construct_mapping(node))
    data.key_marks, data.value_marks = {}, {}
    for k, v in node.value:
        if isinstance(k, yaml.ScalarNode):
            data.key_marks[k.value] = (k.start_mark.line, k.start_mark.column)
            data.value_marks[k.value] = (v.start_mark.line, v.start_mark.column)


_MarkedLoader.add_constructor("tag:yaml.org,2002:map", _construct_marked)


def load_marked(text: str) -> Any:
    r"""Load YAML with key positions on every mapping.

    >>> d = load_marked("a: 1\nb:\n  c: x\n")
    >>> d["b"].key_marks["c"], d.value_marks["a"]
    ((2, 2), (0, 3))
    """
    return yaml.load(text, Loader=_MarkedLoader)
