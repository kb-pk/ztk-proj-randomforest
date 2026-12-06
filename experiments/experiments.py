"""Experiments E1-E4 (report 7.2). Each one selects rows, trains, evaluates and saves results."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from classifier import PARAM_GRID, clean, evaluate, split, train_model
from experiments.data import FULL_ROUNDS, MODES
from experiments.plots import plot_bars, plot_confusion, plot_importances, plot_lines

SEED = 123


def run_one(df: pd.DataFrame, param_grid=PARAM_GRID, shuffle_labels=False) -> dict:
    """Split, train and evaluate on one selected table.

    With `shuffle_labels=True` the training labels are randomly shuffled
    (control group): the model can then only guess, which shows the level of
    random guessing. The test labels stay true.
    """
    X_train, X_test, y_train, y_test = split(clean(df), seed=SEED)
    if shuffle_labels:
        y_train = y_train.sample(frac=1, random_state=SEED).set_axis(y_train.index)
    model = train_model(X_train, y_train, seed=SEED, param_grid=param_grid)
    result = evaluate(model, X_test, y_test)
    result.update(model=model, X_test=X_test, y_test=y_test)
    return result


def select(df: pd.DataFrame, rounds: dict[str, int], mode: str, plaintext: str) -> pd.DataFrame:
    """Rows of the given mode and plaintext, for each cipher only with the given round count."""
    chosen = pd.Series(False, index=df.index)
    for cipher, r in rounds.items():
        chosen |= (df["cipher"] == cipher) & (df["rounds"] == r)
    return df[chosen & (df["mode"] == mode) & (df["plaintext"] == plaintext)]


def recall(cm: pd.DataFrame, cipher: str) -> float:
    """Part of the samples of `cipher` that were recognised correctly."""
    return cm.loc[cipher, cipher] / cm.loc[cipher].sum()


def e1(df: pd.DataFrame, out_dir) -> pd.DataFrame:
    """AES with r rounds vs DES with full rounds, r = 1..10, for each mode and plaintext."""
    out_dir = Path(out_dir)
    rows = []
    for plaintext in df["plaintext"].unique():
        for mode in MODES:
            for r in range(1, FULL_ROUNDS["AES"] + 1):
                data = select(df, {"AES": r, "DES": FULL_ROUNDS["DES"]}, mode, plaintext)
                res = run_one(data)
                rows.append({"plaintext": plaintext, "mode": mode, "aes_rounds": r, "accuracy": res["accuracy"]})
                if r == 1:
                    plot_confusion(res["confusion_matrix"], f"E1: AES 1 round vs DES ({mode}, {plaintext})",
                                   out_dir / f"e1_confusion_{mode}_{plaintext}_r1.png")
    results = pd.DataFrame(rows)
    results.to_csv(out_dir / "e1_accuracy.csv", index=False)
    plot_lines(results.assign(setting=results["mode"] + ", " + results["plaintext"]),
               x="aes_rounds", y="accuracy", line="setting", title="E1: AES (r rounds) vs DES (16 rounds)",
               path=out_dir / "e1_accuracy.png", guess=0.5, threshold=0.88)
    return results


def e2(df: pd.DataFrame, out_dir) -> pd.DataFrame:
    """All 4 ciphers, one data set with random modes, round counts and plaintext formats.

    Compared with the control group: the same procedure with shuffled labels.
    """
    out_dir = Path(out_dir)
    res = run_one(df)
    control = run_one(df, shuffle_labels=True)
    results = pd.DataFrame([{"model": "Random Forest", "accuracy": res["accuracy"]},
                            {"model": "control group (shuffled labels)", "accuracy": control["accuracy"]}])
    results.to_csv(out_dir / "e2_results.csv", index=False)
    (out_dir / "e2_report.txt").write_text(res["report"], encoding="utf-8")
    plot_confusion(res["confusion_matrix"], "E2: all ciphers", out_dir / "e2_confusion.png")
    plot_confusion(control["confusion_matrix"], "E2: control group", out_dir / "e2_control_confusion.png")
    plot_importances(res["feature_importances"], "E2: feature importances", out_dir / "e2_importances.png")

    # Accuracy of the test predictions split by mode and plaintext format.
    test = clean(df).loc[res["X_test"].index]
    test["correct"] = res["model"].predict(res["X_test"]) == res["y_test"]
    by_group = test.groupby(["mode", "plaintext"])["correct"].agg(accuracy="mean", samples="size").reset_index()
    by_group.to_csv(out_dir / "e2_by_group.csv", index=False)
    return results


def e3(df: pd.DataFrame, out_dir) -> pd.DataFrame:
    """All 4 ciphers with random round counts, a separate model for each plaintext format and mode."""
    out_dir = Path(out_dir)
    rows = []
    for plaintext in df["plaintext"].unique():
        for mode in MODES:
            data = df[(df["plaintext"] == plaintext) & (df["mode"] == mode)]
            rows.append({"plaintext": plaintext, "mode": mode, "accuracy": run_one(data)["accuracy"]})
    results = pd.DataFrame(rows)
    results.to_csv(out_dir / "e3_accuracy.csv", index=False)
    plot_bars(results, x="plaintext", y="accuracy", group="mode", title="E3: accuracy per plaintext format",
              path=out_dir / "e3_accuracy.png", guess=0.25)
    return results


def e4(df: pd.DataFrame, out_dir) -> pd.DataFrame:
    """For each cipher X and r = 1..full: X with r rounds, the other ciphers full; default hyperparameters."""
    out_dir = Path(out_dir)
    rows = []
    for plaintext in df["plaintext"].unique():
        for mode in MODES:
            for cipher in ["AES", "DES", "3DES"]:
                for r in range(1, FULL_ROUNDS[cipher] + 1):
                    data = select(df, {**FULL_ROUNDS, cipher: r}, mode, plaintext)
                    res = run_one(data, param_grid=None)
                    rows.append({"plaintext": plaintext, "mode": mode, "cipher": cipher, "rounds": r,
                                 "accuracy": res["accuracy"],
                                 "recall": recall(res["confusion_matrix"], cipher)})
    results = pd.DataFrame(rows)
    results.to_csv(out_dir / "e4_accuracy.csv", index=False)
    for (plaintext, mode), group in results.groupby(["plaintext", "mode"], sort=False):
        plot_lines(group, x="rounds", y="accuracy", line="cipher",
                   title=f"E4: accuracy vs rounds of one cipher ({mode}, {plaintext})",
                   path=out_dir / f"e4_accuracy_{mode}_{plaintext}.png", guess=0.25)
    return results
