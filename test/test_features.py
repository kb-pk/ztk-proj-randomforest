import random

import pytest

from ciphergen.ciphergen import CryptogramCipher, CryptogramGen
from features import FEATURE_NAMES, META_COLUMNS, build_dataset, extract_features

ZEROS = bytes(4096)
ALL_BYTE_VALUES = bytes(range(256)) * 16  # every byte value exactly 16 times
RANDOM = random.Random(0).randbytes(65536)


def test_returns_all_features_in_order():
    assert list(extract_features(RANDOM)) == FEATURE_NAMES


def test_too_short_sample_raises():
    with pytest.raises(ValueError):
        extract_features(bytes(31))


def test_zeros():
    f = extract_features(ZEROS)
    assert f["entropy"] == 0
    assert f["dup_blocks_8"] == pytest.approx(1 - 1 / (4096 // 8))
    assert f["dup_blocks_16"] == pytest.approx(1 - 1 / (4096 // 16))
    assert f["monobit"] == pytest.approx((4096 * 8) ** 0.5)  # all bits equal
    assert f["runs"] == pytest.approx(1 / (4096 * 8))  # one long run
    assert f["autocorr_1"] == 0  # constant data -> defined as 0


def test_uniform_byte_values():
    f = extract_features(ALL_BYTE_VALUES)
    assert f["entropy"] == pytest.approx(8)
    assert f["chi2"] == pytest.approx(0)


def test_random_bytes_look_random():
    f = extract_features(RANDOM)
    assert f["entropy"] > 7.99
    assert f["monobit"] < 4
    assert f["runs"] == pytest.approx(0.5, abs=0.01)
    for name in ("autocorr_1", "autocorr_8", "autocorr_16"):
        assert abs(f[name]) < 0.02
    assert f["dup_blocks_8"] == 0
    assert f["dup_blocks_16"] == 0


def test_build_dataset_columns():
    gen = CryptogramGen(seed=1, block_bitsize=512)
    specs = [(CryptogramCipher.AES, 2), (CryptogramCipher.RC4, 1)]
    df = build_dataset(gen.iterator(lambda i: specs[i], max_iterations=2))

    assert list(df.columns) == FEATURE_NAMES + META_COLUMNS
    assert list(df["cipher"]) == ["AES", "RC4"]
    assert list(df["rounds"]) == [2, 1]
    assert list(df["mode"]) == ["CBC", ""]
