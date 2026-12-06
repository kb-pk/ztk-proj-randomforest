"""Load the feature table and split it into training and test data (report 6.1)."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from features import FEATURE_NAMES

LABEL = "cipher"


def load_features(path: str = "data/features.csv") -> pd.DataFrame:
    """Read the CSV written by main.py, check it and drop duplicate samples."""
    df = pd.read_csv(path)
    return clean(df)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Check a feature table and drop rows with identical features.

    RC4 ignores the mode, so with the same seed the CBC and ECB runs give the
    same RC4 samples. Kept twice, one sample could land in both the train and
    the test set and inflate the accuracy.
    """
    missing = [c for c in FEATURE_NAMES + [LABEL] if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    values = df[FEATURE_NAMES].to_numpy(dtype=float)
    if not np.isfinite(values).all() or df[LABEL].isna().any():
        raise ValueError("Feature table contains missing or infinite values.")
    return df.drop_duplicates(subset=FEATURE_NAMES).reset_index(drop=True)


def split(df: pd.DataFrame, test_size: float = 0.2, seed: int = 123):
    """Return X_train, X_test, y_train, y_test.

    X holds only the feature columns (metadata are never features), y the
    cipher name. Stratified by cipher, so both parts keep the class proportions.
    """
    return train_test_split(
        df[FEATURE_NAMES],
        df[LABEL],
        test_size=test_size,
        stratify=df[LABEL],
        random_state=seed,
    )
