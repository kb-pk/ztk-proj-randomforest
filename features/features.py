"""Statistical features of a single ciphertext.

Each function takes the ciphertext as a NumPy array of bytes (uint8) and
returns one number. `extract_features()` computes all of them at once.
"""

from __future__ import annotations

import numpy as np

MIN_LENGTH = 32  # at least two 16-byte blocks


def entropy(x: np.ndarray) -> float:
    """Shannon entropy of byte values, in bits per byte (0..8)."""
    counts = np.bincount(x, minlength=256)
    p = counts[counts > 0] / len(x)
    return float(-np.sum(p * np.log2(p)))


def chi2(x: np.ndarray) -> float:
    """Chi-square statistic: are all 256 byte values equally frequent?"""
    counts = np.bincount(x, minlength=256)
    expected = len(x) / 256
    return float(np.sum((counts - expected) ** 2) / expected)


def monobit(x: np.ndarray) -> float:
    """NIST SP 800-22 frequency (monobit) statistic: |#ones - #zeros| / sqrt(N)."""
    bits = np.unpackbits(x)
    ones = int(bits.sum())
    zeros = len(bits) - ones
    return abs(ones - zeros) / np.sqrt(len(bits))


def runs(x: np.ndarray) -> float:
    """NIST SP 800-22 runs: number of runs of identical bits divided by N."""
    bits = np.unpackbits(x)
    number_of_runs = 1 + int(np.count_nonzero(bits[1:] != bits[:-1]))
    return number_of_runs / len(bits)


def autocorr(x: np.ndarray, lag: int) -> float:
    """Pearson correlation between byte x[i] and byte x[i + lag]."""
    a = x[:-lag].astype(np.float64)
    b = x[lag:].astype(np.float64)
    if a.std() == 0 or b.std() == 0:
        return 0.0  # correlation is undefined for constant data
    return float(np.corrcoef(a, b)[0, 1])


def dup_blocks(x: np.ndarray, block_size: int) -> float:
    """Fraction of repeated blocks: 1 - unique_blocks / all_blocks."""
    n_blocks = len(x) // block_size
    blocks = x[: n_blocks * block_size].reshape(n_blocks, block_size)
    n_unique = len(np.unique(blocks, axis=0))
    return 1 - n_unique / n_blocks


FEATURES = {
    "entropy": entropy,
    "chi2": chi2,
    "monobit": monobit,
    "runs": runs,
    "autocorr_1": lambda x: autocorr(x, 1),
    "autocorr_8": lambda x: autocorr(x, 8),
    "autocorr_16": lambda x: autocorr(x, 16),
    "dup_blocks_8": lambda x: dup_blocks(x, 8),
    "dup_blocks_16": lambda x: dup_blocks(x, 16),
}

FEATURE_NAMES = list(FEATURES)


def extract_features(data: bytes) -> dict[str, float]:
    """Compute all features of one ciphertext. Keys are in FEATURE_NAMES order."""
    if len(data) < MIN_LENGTH:
        raise ValueError(f"Sample must have at least {MIN_LENGTH} bytes, got {len(data)}.")
    x = np.frombuffer(data, dtype=np.uint8)
    return {name: float(fn(x)) for name, fn in FEATURES.items()}
