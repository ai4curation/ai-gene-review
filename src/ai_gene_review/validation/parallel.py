"""Run a whole-corpus check on several processes without changing its result."""

import os
from collections.abc import Callable, Iterator, Sequence
from concurrent.futures import ProcessPoolExecutor
from typing import Any, TypeVar

T = TypeVar("T")
R = TypeVar("R")

#: Below this many items, starting workers costs more than it saves.
MIN_ITEMS = 200

#: Upper bound on workers: GitHub's standard runner has four cores.
MAX_WORKERS = 4


def ordered_map(
    func: Callable[[T], R],
    items: Sequence[T],
    initializer: Callable[..., None],
    initargs: tuple[Any, ...] = (),
) -> Iterator[R]:
    """Yield ``func(item)`` for every item, in input order.

    *initializer* prepares per-process state (a compiled schema, a baseline). It
    runs once in each worker, or once here when the batch is too small to be
    worth splitting. An exception in a worker is re-raised in the caller, so a
    crash on one file can never read as a pass. A failing *initializer* raises
    ``BrokenProcessPool``; ``multiprocessing.Pool`` would restart the worker forever.

    >>> list(ordered_map(len, ["a", "bcd", ""], lambda: None))
    [1, 3, 0]
    """
    workers = min(MAX_WORKERS, os.cpu_count() or 1)
    if len(items) < MIN_ITEMS or workers == 1:
        initializer(*initargs)
        yield from map(func, items)
        return
    # Small chunks keep the workers evenly loaded: file sizes vary a lot.
    with ProcessPoolExecutor(workers, initializer=initializer, initargs=initargs) as pool:
        yield from pool.map(func, items, chunksize=8)
