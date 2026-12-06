"""Sources of plaintext for the cryptogram generator.

A plaintext source is a function `(rng, length) -> bytes` that returns
`length` bytes of plaintext, using `rng` for any randomness (so the result
depends only on the generator's seed).
"""

from __future__ import annotations

from pathlib import Path
import random
from typing import Callable

PlaintextSource = Callable[[random.Random, int], bytes]


def random_bytes(rng: random.Random, length: int) -> bytes:
    """Uniformly random bytes."""
    return rng.randbytes(length)


def file_fragments(path: str | Path) -> PlaintextSource:
    """Source that returns a fragment of the given file, starting at a random offset."""
    data = Path(path).read_bytes()

    def source(rng: random.Random, length: int) -> bytes:
        if len(data) < length:
            raise ValueError(f"{path} has {len(data)} bytes, sample needs {length}.")
        start = rng.randrange(len(data) - length + 1)
        return data[start : start + length]

    return source
