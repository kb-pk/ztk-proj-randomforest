import hashlib
import pytest
from Crypto.Cipher import AES, ARC4, DES, DES3

from ciphergen.ciphergen import CipherMode, CryptogramCipher, CryptogramGen


def _expected_key_and_iv(seed: int, iter_num: int, step_num: int, cipher: CryptogramCipher) -> tuple[bytes, bytes]:
    key_digest = hashlib.sha256(
        f"{seed}:{iter_num}:{step_num}:{cipher.value}:key".encode("utf-8")
    ).digest()
    iv_digest = hashlib.sha256(
        f"{seed}:{iter_num}:{step_num}:{cipher.value}:iv".encode("utf-8")
    ).digest()

    if cipher == CryptogramCipher.AES:
        return key_digest[:16], iv_digest[:16]
    if cipher == CryptogramCipher.AES_256:
        return key_digest[:32], iv_digest[:16]
    if cipher == CryptogramCipher.DES:
        return key_digest[:8], iv_digest[:8]
    if cipher == CryptogramCipher.TRIPLE_DES:
        return key_digest[:24], iv_digest[:8]
    if cipher == CryptogramCipher.RC4:
        return key_digest[:16], b""
    raise ValueError(f"Unsupported cipher: {cipher}")


def _pycrypto_encrypt_block_cipher(
    crypto_mod,
    block_size: int,
    key: bytes,
    iv: bytes,
    plaintext: bytes,
    mode: CipherMode,
) -> bytes:
    if mode == CipherMode.ECB:
        out = bytearray()
        for offset in range(0, len(plaintext), block_size):
            chunk = plaintext[offset : offset + block_size].ljust(block_size, b"\x00")
            enc = crypto_mod.new(key, crypto_mod.MODE_ECB)
            out.extend(enc.encrypt(chunk))
        return bytes(out[: len(plaintext)])

    if mode == CipherMode.CBC:
        out = bytearray()
        prev = iv[:block_size]
        for offset in range(0, len(plaintext), block_size):
            chunk = plaintext[offset : offset + block_size].ljust(block_size, b"\x00")
            xored = bytes(a ^ b for a, b in zip(chunk, prev))
            enc = crypto_mod.new(key, crypto_mod.MODE_ECB)
            ct_block = enc.encrypt(xored)
            out.extend(ct_block)
            prev = ct_block
        return bytes(out[: len(plaintext)])

    if mode == CipherMode.CTR:
        half = block_size // 2
        nonce = iv[:half]
        initial_value = int.from_bytes(iv[half:block_size], "big")
        enc = crypto_mod.new(key, crypto_mod.MODE_CTR, nonce=nonce, initial_value=initial_value)
        return enc.encrypt(plaintext)

    raise ValueError(f"Unsupported mode: {mode}")


@pytest.mark.parametrize("mode", [CipherMode.ECB, CipherMode.CBC, CipherMode.CTR])
def test_aes128_full_rounds_matches_pycrypto(mode: CipherMode) -> None:
    seed = 42
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)
    item = next(gen.iterator(lambda _: (CryptogramCipher.AES, 10, mode), max_iterations=1))

    key, iv = _expected_key_and_iv(seed, item.iteration, item.round_num, CryptogramCipher.AES)
    expected = _pycrypto_encrypt_block_cipher(AES, 16, key, iv, item.plaintext, mode)
    assert item.ciphertext == expected


@pytest.mark.parametrize("mode", [CipherMode.ECB, CipherMode.CBC, CipherMode.CTR])
def test_aes256_full_rounds_matches_pycrypto(mode: CipherMode) -> None:
    seed = 42
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)
    item = next(gen.iterator(lambda _: (CryptogramCipher.AES_256, 14, mode), max_iterations=1))

    key, iv = _expected_key_and_iv(seed, item.iteration, item.round_num, CryptogramCipher.AES_256)
    expected = _pycrypto_encrypt_block_cipher(AES, 16, key, iv, item.plaintext, mode)
    assert item.ciphertext == expected


@pytest.mark.parametrize("mode", [CipherMode.ECB, CipherMode.CBC, CipherMode.CTR])
def test_des_full_rounds_matches_pycrypto(mode: CipherMode) -> None:
    seed = 42
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)
    item = next(gen.iterator(lambda _: (CryptogramCipher.DES, 16, mode), max_iterations=1))

    key, iv = _expected_key_and_iv(seed, item.iteration, item.round_num, CryptogramCipher.DES)
    expected = _pycrypto_encrypt_block_cipher(DES, 8, key, iv, item.plaintext, mode)
    assert item.ciphertext == expected


@pytest.mark.parametrize("mode", [CipherMode.ECB, CipherMode.CBC, CipherMode.CTR])
def test_triple_des_full_rounds_matches_pycrypto(mode: CipherMode) -> None:
    seed = 42
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)
    item = next(gen.iterator(lambda _: (CryptogramCipher.TRIPLE_DES, 16, mode), max_iterations=1))

    key, iv = _expected_key_and_iv(seed, item.iteration, item.round_num, CryptogramCipher.TRIPLE_DES)
    expected = _pycrypto_encrypt_block_cipher(DES3, 8, key, iv, item.plaintext, mode)
    assert item.ciphertext == expected


def test_rc4_matches_pycrypto() -> None:
    seed = 42
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)
    item = next(gen.iterator(lambda _: (CryptogramCipher.RC4, 1), max_iterations=1))

    key, _ = _expected_key_and_iv(seed, item.iteration, item.round_num, CryptogramCipher.RC4)
    expected = ARC4.new(key).encrypt(item.plaintext)
    assert item.ciphertext == expected
