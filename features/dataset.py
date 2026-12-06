"""Turn generated cryptograms into a table of features (one row per sample)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Iterable

import pandas as pd

from features.features import extract_features

if TYPE_CHECKING:
    from ciphergen.ciphergen import Cryptogram

# Metadata columns, NOT features: `cipher` is the label, `rounds` and `mode`
# are only used to select data in experiments.
META_COLUMNS = ["cipher", "rounds", "mode"]


def build_dataset(cryptograms: Iterable[Cryptogram]) -> pd.DataFrame:
    """Compute features for every cryptogram. Feature columns first, then META_COLUMNS."""
    rows = []
    for c in cryptograms:
        row = extract_features(c.ciphertext)
        row["cipher"] = c.cipher.value
        row["rounds"] = c.rounds
        row["mode"] = c.mode.value if c.mode is not None else ""  # RC4 has no mode
        rows.append(row)
    return pd.DataFrame(rows)
