## USAGE

1. Install the dependencies in `requirements.txt`.
2. Run `python main.py`: for each mode (CBC, ECB) and each plaintext source (random bytes, txt, docx, pdf, png, csv) it generates 100 samples (4096 bytes each, full rounds) for each of AES, DES, 3DES, RC4. It saves all features to `data/features.csv`, boxplots to `results/<plaintext>_<mode>/`, and prints mean feature values (takes ~15 min).
3. Run `python train.py`: trains Random Forest on `data/features.csv` (with hyperparameter tuning), prints test metrics, saves the model to `models/rf.joblib` and classifies a few new ciphertexts as a demo (takes ~1 min).

## TESTS

- `test/test_ciphers_vs_pycrypto.py`: 13 tests that check whether full-rounds cipher implementations (with aligned block sizes, e.g. 512b) produce the same ciphertext given the same plaintext as the PyCryptodome implementations.
- `test/test_features.py`: known-value tests of the feature extraction module.
- `test/test_classifier.py`: tests of the classification module on small synthetic tables.

To run tests do `python -m pytest`.

## CONTEXT

The `/docs` directory contains the documents defining the project.

## PLAINTEXT SOURCES

`CryptogramGen(..., plaintext_source=...)` decides what is encrypted. Sources are in `ciphergen/plaintexts.py`; each is a function `(rng, length) -> bytes`:

- `random_bytes` (default) — uniformly random bytes;
- `file_fragments(path)` — a fragment of the file starting at a random offset (the file must be at least one sample long).

Both use the generator's `rng`, so results depend only on the seed. Input files are in `plaintexts/` (tracked in git, unlike `data/` with generated output):

| File | Content | Note |
|---|---|---|
| `lorem_ipsum.txt` | plain text | strongly structured |
| `features_sample.csv` | numeric CSV (copy of an earlier `data/features.csv`) | structured text |
| `formatted_word.docx` | Word document | ZIP-compressed, close to random |
| `pdf_file.pdf` | PDF document | mostly compressed streams |
| `boxplot_entropy.png` | boxplot image | deflate-compressed |

```python
from ciphergen.plaintexts import file_fragments
gen = CryptogramGen(seed=123, block_bitsize=32768, plaintext_source=file_fragments("plaintexts/lorem_ipsum.txt"))
```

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
entropy,chi2,monobit,runs,autocorr_1,autocorr_8,autocorr_16,dup_blocks_8,dup_blocks_16,cipher,rounds,mode,plaintext
7.95,248.1,0.42,0.501,0.003,-0.012,0.008,0.0,0.0,AES,4,CBC,txt
```

The last four columns (`META_COLUMNS`) are metadata, **not features**: `cipher` is the label, `rounds`, `mode` and `plaintext` (name of the plaintext source) are only used to select data in experiments. `build_dataset()` leaves `mode` empty for RC4; `main.py` overwrites it with the mode setting of the run, so RC4 rows can be selected together with the block ciphers. The classifier reads only the `FEATURE_NAMES` columns. `data/` goes to `.gitignore`, since it can be regenerated from the seed.

### Usage (see `main.py`)

```python
gen = CryptogramGen(seed=123, block_bitsize=...)
cryptograms = gen.iterator(yielder, max_iterations=4000)
df = build_dataset(cryptograms, plaintext="random")
df.to_csv("data/features.csv", index=False)
```

### Preliminary analysis (report 5.3)

`plot_feature_boxplots(df, out_dir)` saves one PNG per feature (boxplot, one box per cipher) to `out_dir` (`main.py` uses `results/<plaintext>_<mode>/`).

### Tests (`test/test_features.py`)

Known-value checks, no randomness needed:

- all zeros → `entropy == 0`, `dup_blocks_8 == dup_blocks_16 == 1`, maximal `monobit`;
- `bytes(range(256)) * 16` → `entropy == 8`, `chi2 == 0`;
- seeded random bytes → `entropy` close to 8, `runs` close to 0.5, autocorrelations close to 0;
- `extract_features()` returns exactly `FEATURE_NAMES`, in that order.

## CLASSIFICATION MODULE

Goal: learn from the feature table which cipher produced a sample, and then name the cipher of a new ciphertext. Described in report chapter 6.

### Place in the pipeline

```
data/features.csv  →  preprocessing  →  Random Forest (train + tune)  →  models/rf.joblib  →  classify(new ciphertext)
```

The module reads the CSV written by `main.py`, so training does not have to regenerate the data (generation takes ~15 min, training seconds). It does not know how the data was generated: experiments (chapter 7) choose the rows (mode, plaintext, rounds) with plain pandas filters and pass them in.

### Files

```
classifier/
  __init__.py        # re-exports the public API
  preprocessing.py   # load and check the CSV, split into train / test   (report 6.1)
  model.py           # train (with tuning), evaluate, save / load, classify (report 6.2, 6.3)
train.py             # script: CSV -> trained model + printed metrics
test/
  test_classifier.py
```

### Public API

```python
from classifier import load_features, clean, split, train_model, evaluate, save_model, load_model, classify

load_features(path="data/features.csv") -> DataFrame   # read CSV + clean()
clean(df) -> DataFrame                                  # checks + drop duplicates (for tables built in memory)
split(df, test_size=0.2, seed=123) -> X_train, X_test, y_train, y_test
train_model(X_train, y_train, seed=123, param_grid=PARAM_GRID) -> RandomForestClassifier
evaluate(model, X_test, y_test) -> dict          # accuracy, per-class report, confusion matrix, feature importances
save_model(model, path) / load_model(path)
classify(model, ciphertext: bytes) -> str        # e.g. "AES"
```

### Preprocessing (`preprocessing.py`)

- `load_features()` reads the CSV and passes it to `clean()`, which checks it: all `FEATURE_NAMES` and `cipher` columns present, no missing or infinite values (otherwise `ValueError`).
- It drops rows with identical features. RC4 ignores the mode, so with the same seed the CBC and ECB runs produce the same 600 RC4 samples. Kept twice, the same sample could land in both train and test sets and inflate the accuracy.
- `split()` keeps only the `FEATURE_NAMES` columns as `X` (metadata are never features) and `cipher` as `y`. Split 80/20, stratified by `cipher` (same class proportions in both parts), fixed seed.
- No label encoding: scikit-learn accepts cipher names as labels. No feature scaling: a tree only compares a feature with a threshold, so the scale does not matter.

### Model (`model.py`)

- `RandomForestClassifier` from scikit-learn, `random_state=seed`, `n_jobs=-1`.
- Hyperparameters chosen with `GridSearchCV` (5-fold cross-validation, accuracy) **on the training set only**; the test set is used once, at the end:

| Hyperparameter | Meaning | Checked values |
|---|---|---|
| `n_estimators` | number of trees | 100, 300 |
| `max_depth` | max tree depth | None, 10, 20 |
| `min_samples_leaf` | min samples in a leaf | 1, 3, 5 |

  18 combinations × 5 folds = 90 small fits, below a minute for a few thousand rows. `param_grid=None` skips the search and uses scikit-learn defaults (for quick runs, e.g. many trainings in experiment E4).
- `evaluate()` returns numbers only (accuracy, `classification_report`, confusion matrix as a DataFrame, `feature_importances_` as a Series). Plots of them belong to the experiments module (chapter 7).
- `save_model()` / `load_model()` use `joblib`; models go to `models/` (in `.gitignore`).
- `classify()` computes `extract_features(ciphertext)` – the same function that built the training data – and returns the predicted cipher name.

### Script (`train.py`)

```
python train.py
```

Loads `data/features.csv`, splits, tunes and trains, prints the chosen hyperparameters, test accuracy, confusion matrix and feature importances, saves `models/rf.joblib`, and as a demo generates four new ciphertexts (one per cipher, ECB, lorem ipsum, seed 999 – not in the training data) and prints the cipher `classify()` returns for each. Takes ~1 min.

Result on the current CSV (full rounds only, 4200 samples after removing duplicates): chosen `n_estimators=300, max_depth=10, min_samples_leaf=1`, test accuracy 0.33 (always answering the largest class would give 0.29). CBC and random-plaintext samples look random, so on them the model can only guess; on ECB with txt / csv it recognises AES by its block size; DES and 3DES stay confused. Reduced-round data (needed for the main criterion, AES with fewer rounds vs DES, Accuracy > 88%) will be generated by the experiments module.

### Tests (`test/test_classifier.py`)

- `load_features()` drops duplicate rows and rejects missing values;
- `split()` returns only `FEATURE_NAMES` columns and keeps class proportions;
- on a small synthetic table with two clearly separable classes the model reaches accuracy 1.0;
- a saved and loaded model gives the same predictions;
- `classify()` returns one of the known cipher names.

New dependency: `scikit-learn` (brings `joblib`), added to `requirements.txt`.
