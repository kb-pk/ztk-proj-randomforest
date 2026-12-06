"""Boxplots of feature distributions per cipher (report section 5.3)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save to files only, no window
import matplotlib.pyplot as plt
import pandas as pd

from features.features import FEATURE_NAMES


def plot_feature_boxplots(df: pd.DataFrame, out_dir: str | Path) -> None:
    """Save one PNG per feature: a box for each cipher."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ciphers = list(df["cipher"].unique())

    for name in FEATURE_NAMES:
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.boxplot([df.loc[df["cipher"] == c, name] for c in ciphers])
        ax.set_xticks(range(1, len(ciphers) + 1), ciphers)
        ax.set_title(name)
        ax.set_xlabel("cipher")
        ax.set_ylabel(name)
        fig.tight_layout()
        fig.savefig(out_dir / f"boxplot_{name}.png", dpi=120)
        plt.close(fig)
