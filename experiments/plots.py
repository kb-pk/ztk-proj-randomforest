"""Figures for report section 7.5."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save to files only, no window
import matplotlib.pyplot as plt
import pandas as pd


def _save(fig, path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def plot_confusion(cm: pd.DataFrame, title: str, path) -> None:
    """Confusion matrix: rows = true cipher, columns = predicted cipher."""
    fig, ax = plt.subplots(figsize=(4.5, 4))
    ax.imshow(cm.to_numpy(), cmap="Blues")
    ax.set_xticks(range(len(cm.columns)), cm.columns)
    ax.set_yticks(range(len(cm.index)), cm.index)
    limit = cm.to_numpy().max() / 2
    for i in range(len(cm.index)):
        for j in range(len(cm.columns)):
            value = cm.iat[i, j]
            ax.text(j, i, value, ha="center", va="center", color="white" if value > limit else "black")
    ax.set_xlabel("predicted")
    ax.set_ylabel("true")
    ax.set_title(title)
    _save(fig, path)


def plot_importances(importances: pd.Series, title: str, path) -> None:
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(importances.index[::-1], importances.to_numpy()[::-1])
    ax.set_xlabel("importance")
    ax.set_title(title)
    _save(fig, path)


def plot_lines(df: pd.DataFrame, x: str, y: str, line: str, title: str, path, guess: float, threshold=None) -> None:
    """One line per value of column `line`; dashed line = random guessing."""
    fig, ax = plt.subplots(figsize=(7, 4))
    for name, group in df.groupby(line, sort=False):
        ax.plot(group[x], group[y], marker="o", label=str(name))
    ax.axhline(guess, color="gray", linestyle="--", label=f"guessing ({guess:.2f})")
    if threshold is not None:
        ax.axhline(threshold, color="red", linestyle=":", label=f"threshold ({threshold:.2f})")
    ax.set_xticks(sorted(df[x].unique()))
    ax.set_ylim(0, 1.05)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(title)
    ax.legend(fontsize=8)
    _save(fig, path)


def plot_bars(df: pd.DataFrame, x: str, y: str, group: str, title: str, path, guess: float) -> None:
    """Grouped bars: one group per value of `x`, one bar per value of `group`."""
    table = df.pivot(index=x, columns=group, values=y).reindex(df[x].unique())
    fig, ax = plt.subplots(figsize=(7, 4))
    table.plot.bar(ax=ax, rot=0)
    ax.axhline(guess, color="gray", linestyle="--", label=f"guessing ({guess:.2f})")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel(y)
    ax.set_title(title)
    ax.legend(fontsize=8)
    _save(fig, path)
