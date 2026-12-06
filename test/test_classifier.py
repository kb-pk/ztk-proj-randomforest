import random

import numpy as np
import pandas as pd
import pytest

from classifier import clean, classify, evaluate, load_features, load_model, save_model, split, train_model
from features import FEATURE_NAMES, extract_features


def separable_table(n_per_class=50):
    """Two classes whose features are far apart: A around 0, B around 10."""
    rng = np.random.default_rng(0)
    a = pd.DataFrame(rng.normal(0, 1, (n_per_class, len(FEATURE_NAMES))), columns=FEATURE_NAMES)
    b = pd.DataFrame(rng.normal(10, 1, (n_per_class, len(FEATURE_NAMES))), columns=FEATURE_NAMES)
    a["cipher"], b["cipher"] = "A", "B"
    return pd.concat([a, b], ignore_index=True)


def test_load_features_drops_duplicates(tmp_path):
    df = separable_table()
    path = tmp_path / "features.csv"
    pd.concat([df, df.iloc[:5]]).to_csv(path, index=False)
    assert len(load_features(path)) == len(df)


def test_clean_rejects_missing_values():
    df = separable_table()
    df.loc[0, "entropy"] = np.nan
    with pytest.raises(ValueError):
        clean(df)


def test_split_uses_only_features_and_keeps_proportions():
    df = separable_table()
    df["mode"] = "ECB"  # metadata must not become a feature
    X_train, X_test, y_train, y_test = split(df, test_size=0.2, seed=1)
    assert list(X_train.columns) == FEATURE_NAMES
    assert len(X_test) == 20
    assert (y_test == "A").sum() == (y_test == "B").sum() == 10


def test_separable_classes_give_full_accuracy():
    X_train, X_test, y_train, y_test = split(separable_table())
    model = train_model(X_train, y_train, param_grid=None)
    assert evaluate(model, X_test, y_test)["accuracy"] == 1.0


def test_save_and_load_give_same_predictions(tmp_path):
    X_train, X_test, y_train, _ = split(separable_table())
    model = train_model(X_train, y_train, param_grid=None)
    path = tmp_path / "rf.joblib"
    save_model(model, path)
    assert list(load_model(path).predict(X_test)) == list(model.predict(X_test))


def test_classify_returns_known_cipher_name():
    # "RC4" = random bytes, "AES" = repeated text; easy to tell apart.
    rng = random.Random(0)
    rows = []
    for _ in range(20):
        rows.append({**extract_features(rng.randbytes(1024)), "cipher": "RC4"})
        start = rng.randrange(26)
        text = bytes(ord("a") + (start + i) % 26 for i in range(1024))
        rows.append({**extract_features(text), "cipher": "AES"})
    df = pd.DataFrame(rows)
    model = train_model(df[FEATURE_NAMES], df["cipher"], param_grid=None)
    assert classify(model, rng.randbytes(1024)) == "RC4"
