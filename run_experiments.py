"""Run experiments E1-E4 (report 7.2) and save tables and figures to results/experiments/.

python run_experiments.py          # all experiments
python run_experiments.py E1 E4    # only the selected ones

Data sets are generated on the first run and cached in data/ (delete a file to regenerate it).
"""

import os
from pathlib import Path
import platform
import sys

import matplotlib
import numpy
import pandas as pd
import sklearn

from experiments import e1, e2, e3, e4
from experiments.data import MODES, PLAINTEXT_FILES, load_or_generate, random_rounds_specs, rounds_specs

SEED = 123
OUT_DIR = Path("results/experiments")
ALL_PLAINTEXTS = list(PLAINTEXT_FILES)  # random, txt, csv, docx, pdf, png


def rounds_data():
    """E1, E4: every round count of every cipher; txt and csv; CBC and ECB; 200 samples each."""
    return load_or_generate("data/rounds.csv", rounds_specs(["txt", "csv"], samples_per_config=200), SEED)


def realistic_data():
    """E2: 500 samples per cipher; mode, round count and plaintext format drawn at random for each sample."""
    specs = random_rounds_specs(ALL_PLAINTEXTS, MODES, samples_per_cipher=500, seed=SEED)
    return load_or_generate("data/random_rounds.csv", specs, SEED + 10_000)


def formats_data():
    """E3: for each plaintext format and mode 200 samples per cipher, random round counts."""
    specs = [
        spec
        for plaintext in ALL_PLAINTEXTS
        for mode in MODES
        for spec in random_rounds_specs([plaintext], [mode], samples_per_cipher=200, seed=SEED)
    ]
    return load_or_generate("data/random_rounds_per_format.csv", specs, SEED + 20_000)


def save_environment():
    """Versions of Python and libraries (report 7.1)."""
    lines = [
        f"Python {sys.version.split()[0]}",
        f"{platform.system()} {platform.release()}, {os.cpu_count()} CPU threads",
        f"numpy {numpy.__version__}",
        f"pandas {pd.__version__}",
        f"scikit-learn {sklearn.__version__}",
        f"matplotlib {matplotlib.__version__}",
        f"seed {SEED}",
    ]
    (OUT_DIR / "environment.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    selected = [a.upper() for a in sys.argv[1:]] or ["E1", "E2", "E3", "E4"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    save_environment()
    pd.set_option("display.width", 200)

    if "E1" in selected or "E4" in selected:
        rounds = rounds_data()
    if "E1" in selected:
        print("\nE1: AES (r rounds) vs DES (16 rounds) - accuracy")
        res = e1(rounds, OUT_DIR)
        print(res.pivot_table(index=["plaintext", "mode"], columns="aes_rounds", values="accuracy").round(2).to_string())
    if "E2" in selected:
        print("\nE2: all ciphers, random modes, rounds and formats")
        print(e2(realistic_data(), OUT_DIR).round(3).to_string(index=False))
    if "E3" in selected:
        print("\nE3: accuracy per plaintext format (random rounds)")
        res = e3(formats_data(), OUT_DIR)
        print(res.pivot(index="plaintext", columns="mode", values="accuracy").round(3).to_string())
    if "E4" in selected:
        print("\nE4: accuracy when one cipher has r rounds (others full)")
        res = e4(rounds, OUT_DIR)
        print(res.pivot_table(index=["plaintext", "mode", "cipher"], columns="rounds", values="accuracy")
              .round(2).to_string())

    print(f"\nResults saved to {OUT_DIR}/")


if __name__ == "__main__":
    main()
