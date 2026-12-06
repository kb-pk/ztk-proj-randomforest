"""Random Forest model: training with tuning, evaluation, saving and use (report 6.2, 6.3)."""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import GridSearchCV

from features import FEATURE_NAMES, extract_features

# Hyperparameter values checked by GridSearchCV.
PARAM_GRID = {
    "n_estimators": [100, 300],
    "max_depth": [None, 10, 20],
    "min_samples_leaf": [1, 3, 5],
}


def train_model(X_train, y_train, seed: int = 123, param_grid: dict | None = PARAM_GRID):
    """Train a Random Forest.

    With `param_grid`, hyperparameters are chosen by 5-fold cross-validation
    on the training data only; the best model is then refit on all of it.
    With `param_grid=None`, scikit-learn defaults are used (quick runs).
    """
    forest = RandomForestClassifier(random_state=seed, n_jobs=-1)
    if param_grid is None:
        return forest.fit(X_train, y_train)
    search = GridSearchCV(forest, param_grid, cv=5, scoring="accuracy")
    search.fit(X_train, y_train)
    return search.best_estimator_


def evaluate(model, X_test, y_test) -> dict:
    """Metrics on the test set (numbers only; plots are made by the experiments)."""
    y_pred = model.predict(X_test)
    labels = list(model.classes_)
    return {
        "accuracy": accuracy_score(y_test, y_pred),
        "report": classification_report(y_test, y_pred, zero_division=0),
        # rows = true cipher, columns = predicted cipher
        "confusion_matrix": pd.DataFrame(
            confusion_matrix(y_test, y_pred, labels=labels), index=labels, columns=labels
        ),
        "feature_importances": pd.Series(model.feature_importances_, index=FEATURE_NAMES)
        .sort_values(ascending=False),
    }


def save_model(model, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)


def load_model(path: str | Path):
    return joblib.load(path)


def classify(model, ciphertext: bytes) -> str:
    """Name the cipher of one ciphertext, using the same features as in training."""
    features = pd.DataFrame([extract_features(ciphertext)], columns=FEATURE_NAMES)
    return str(model.predict(features)[0])
