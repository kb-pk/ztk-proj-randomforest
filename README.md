## USAGE

1. Install the dependencies in `requirements.txt`.
2. Run `python main.py`: generates 200 samples (4096 bytes each, CBC, full rounds) for each of AES, DES, 3DES, RC4, saves their features to `data/features.csv` and feature boxplots to `results/`, and prints mean feature values per cipher (takes ~3 min).

## TESTS

- `test/test_ciphers_vs_pycrypto.py`: 13 tests that check whether full-rounds cipher implementations (with aligned block sizes, e.g. 512b) produce the same ciphertext given the same plaintext as the PyCryptodome implementations.
- `test/test_features.py`: known-value tests of the feature extraction module.

To run tests do `python -m pytest`.

## CONTEXT

The `/docs` directory contains the documents defining the project.

## FEATURE EXTRACTION MODULE

Goal: turn one ciphertext (`bytes`) into a fixed-length vector of numbers (features) that Random Forest can learn from. Described in report chapter 5.

### Place in the pipeline

```
ciphergen (Cryptogram objects)  →  features (1 Cryptogram = 1 CSV row)  →  classifier  →  experiments
```

The module works directly on `Cryptogram` objects yielded by `CryptogramGen.iterator()` — no intermediate `.bin` files.

### Files

```
features/
  __init__.py     # re-exports the public API
  features.py     # one small function per feature + extract_features()
  dataset.py      # Cryptograms -> pandas DataFrame (-> CSV)
  plots.py        # boxplots of features per cipher (report 5.3)
test/
  test_features.py
```

### Public API

```python
from features import FEATURE_NAMES, extract_features, build_dataset

extract_features(data: bytes) -> dict[str, float]      # one ciphertext -> features
build_dataset(cryptograms) -> pandas.DataFrame          # many Cryptograms -> table
```

`extract_features()` is used both to build the training data and to classify a single new ciphertext (report 6.3), so both always use exactly the same features.

### Feature list

`n` = sample length in bytes, `N = 8n` = length in bits, `x` = sequence of byte values.

| Column | What it measures | Formula | Random data |
|---|---|---|---|
| `entropy` | how evenly byte values are spread | `H = −Σ p_i · log2(p_i)` over the 256 byte values | ≈ 8 |
| `chi2` | whether all 256 byte values are equally frequent | `Σ (O_i − n/256)² / (n/256)` | ≈ 255 |
| `monobit` | balance of 0s and 1s (NIST SP 800-22, test 2.1) | `\|#ones − #zeros\| / √N` | small (≈ 0–2) |
| `runs` | runs of identical bits in a row (NIST SP 800-22, test 2.3) | `number of runs / N` | ≈ 0.5 |
| `autocorr_1` | similarity to a copy shifted by 1 byte | Pearson correlation of `x[i]` and `x[i+1]` | ≈ 0 |
| `autocorr_8` | as above, shift 8 bytes (DES / 3DES block size) | Pearson correlation of `x[i]` and `x[i+8]` | ≈ 0 |
| `autocorr_16` | as above, shift 16 bytes (AES block size) | Pearson correlation of `x[i]` and `x[i+16]` | ≈ 0 |
| `dup_blocks_8` | repeated 8-byte blocks (reveals block size / ECB) | `1 − unique_blocks / all_blocks` | 0 |
| `dup_blocks_16` | repeated 16-byte blocks | `1 − unique_blocks / all_blocks` | 0 |

The first three rows are required by the project description, the rest are the proposed extensions from `DOCUMENTATION.md` (5.1). 9 features in total, each a few lines of NumPy.

Edge cases: constant data has zero variance, so Pearson correlation is undefined — the function returns `0.0`. Samples shorter than 32 bytes raise `ValueError`.

### CSV format

`data/features.csv`, one row per sample:

```
entropy,chi2,monobit,runs,autocorr_1,autocorr_8,autocorr_16,dup_blocks_8,dup_blocks_16,cipher,rounds,mode
7.95,248.1,0.42,0.501,0.003,-0.012,0.008,0.0,0.0,AES,4,CBC
```

The last three columns are metadata, **not features**: `cipher` is the label, `rounds` and `mode` are only used to select data in experiments (`mode` is empty for RC4). The classifier reads only the `FEATURE_NAMES` columns. `data/` goes to `.gitignore`, since it can be regenerated from the seed.

### Usage (see `main.py`)

```python
gen = CryptogramGen(seed=123, block_bitsize=...)
cryptograms = gen.iterator(yielder, max_iterations=4000)
df = build_dataset(cryptograms)
df.to_csv("data/features.csv", index=False)
```

### Preliminary analysis (report 5.3)

`plot_feature_boxplots(df, out_dir)` saves one PNG per feature (boxplot, one box per cipher) to `results/`.

### Tests (`test/test_features.py`)

Known-value checks, no randomness needed:

- all zeros → `entropy == 0`, `dup_blocks_8 == dup_blocks_16 == 1`, maximal `monobit`;
- `bytes(range(256)) * 16` → `entropy == 8`, `chi2 == 0`;
- seeded random bytes → `entropy` close to 8, `runs` close to 0.5, autocorrelations close to 0;
- `extract_features()` returns exactly `FEATURE_NAMES`, in that order.
