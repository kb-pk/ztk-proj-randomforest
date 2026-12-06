from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import hashlib
import importlib
import random
from typing import Callable, Iterator

from ciphergen.ciphers.aes import aes_block_rounds
from ciphergen.ciphers.des import des_block_rounds
from ciphergen.ciphers.rc4 import rc4_rounds
from ciphergen.plaintexts import PlaintextSource, random_bytes

triple_des_block_rounds = importlib.import_module("ciphergen.ciphers.3des").triple_des_block_rounds


def _xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


class CryptogramCipher(str, Enum):
    AES = "AES"
    AES_256 = "AES-256"
    DES = "DES"
    TRIPLE_DES = "3DES"
    RC4 = "RC4"


class CipherMode(str, Enum):
    ECB = "ECB"
    CBC = "CBC"
    CTR = "CTR"


@dataclass(frozen=True)
class Cryptogram:
    iteration: int
    round_num: int
    rounds: int
    cipher: CryptogramCipher
    mode: CipherMode | None
    plaintext: bytes
    ciphertext: bytes


def _apply_block_mode(
    data: bytes,
    block_size: int,
    mode: CipherMode,
    iv_or_nonce: bytes,
    encrypt_block_fn: Callable[[bytes], bytes],
) -> bytes:
    out = bytearray()

    if mode == CipherMode.ECB:
        for offset in range(0, len(data), block_size):
            chunk = data[offset : offset + block_size].ljust(block_size, b"\x00")
            out.extend(encrypt_block_fn(chunk))
        return bytes(out[: len(data)])

    if mode == CipherMode.CBC:
        prev = iv_or_nonce[:block_size]
        for offset in range(0, len(data), block_size):
            chunk = data[offset : offset + block_size].ljust(block_size, b"\x00")
            xored = _xor_bytes(chunk, prev)
            ct_block = encrypt_block_fn(xored)
            out.extend(ct_block)
            prev = ct_block
        return bytes(out[: len(data)])

    if mode == CipherMode.CTR:
        half = block_size // 2
        nonce = iv_or_nonce[:half]
        counter = int.from_bytes(iv_or_nonce[half:block_size], "big")
        counter_mask = (1 << (half * 8)) - 1

        for offset in range(0, len(data), block_size):
            chunk = data[offset : offset + block_size]
            ctr_block = nonce + (counter & counter_mask).to_bytes(half, "big")
            keystream_block = encrypt_block_fn(ctr_block)
            out.extend(_xor_bytes(chunk, keystream_block[: len(chunk)]))
            counter += 1
        return bytes(out)

    raise ValueError(f"Unsupported mode: {mode}")


class CryptogramGen:
    def __init__(
        self,
        seed: int,
        block_bitsize: int,
        default_mode: CipherMode = CipherMode.CBC,
        plaintext_source: PlaintextSource = random_bytes,
    ) -> None:
        if block_bitsize <= 0 or block_bitsize % 8 != 0:
            raise ValueError("block_bitsize must be a positive multiple of 8.")
        self.seed = seed
        self.block_bitsize = block_bitsize
        self.block_bytesize = block_bitsize // 8
        self.default_mode = default_mode
        self.plaintext_source = plaintext_source
        self._rng = random.Random(seed)

    def _derive_key_and_iv(
        self, cipher: CryptogramCipher, iter_num: int, step_num: int
    ) -> tuple[bytes, bytes]:
        key_digest = hashlib.sha256(
            f"{self.seed}:{iter_num}:{step_num}:{cipher.value}:key".encode("utf-8")
        ).digest()
        iv_digest = hashlib.sha256(
            f"{self.seed}:{iter_num}:{step_num}:{cipher.value}:iv".encode("utf-8")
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

    def _encrypt_with_rounds(
        self,
        cipher_type: CryptogramCipher,
        mode: CipherMode,
        key: bytes,
        iv: bytes,
        block: bytes,
        rounds: int,
    ) -> bytes:
        if rounds < 1:
            raise ValueError("rounds must be >= 1")

        if cipher_type == CryptogramCipher.AES:
            if rounds > 10:
                raise ValueError("AES-128 supports at most 10 rounds.")
            return _apply_block_mode(
                block,
                block_size=16,
                mode=mode,
                iv_or_nonce=iv,
                encrypt_block_fn=lambda b: aes_block_rounds(b, key, rounds),
            )

        if cipher_type == CryptogramCipher.AES_256:
            if rounds > 14:
                raise ValueError("AES-256 supports at most 14 rounds.")
            return _apply_block_mode(
                block,
                block_size=16,
                mode=mode,
                iv_or_nonce=iv,
                encrypt_block_fn=lambda b: aes_block_rounds(b, key, rounds),
            )

        if cipher_type == CryptogramCipher.DES:
            if rounds > 16:
                raise ValueError("DES supports at most 16 rounds.")
            return _apply_block_mode(
                block,
                block_size=8,
                mode=mode,
                iv_or_nonce=iv,
                encrypt_block_fn=lambda b: des_block_rounds(b, key, rounds, decrypt=False),
            )

        if cipher_type == CryptogramCipher.TRIPLE_DES:
            if rounds > 16:
                raise ValueError("3DES supports at most 16 rounds per stage.")
            return _apply_block_mode(
                block,
                block_size=8,
                mode=mode,
                iv_or_nonce=iv,
                encrypt_block_fn=lambda b: triple_des_block_rounds(b, key, rounds),
            )

        if cipher_type == CryptogramCipher.RC4:
            return rc4_rounds(block, key, rounds)

        raise ValueError(f"Unsupported cipher: {cipher_type}")

    def iterator(
        self,
        yielder: Callable[[int], tuple[CryptogramCipher, int] | tuple[CryptogramCipher, int, CipherMode]],
        max_iterations: int | None = None,
    ) -> Iterator[Cryptogram]:
        iter_num = 0
        step_num = 0
        while max_iterations is None or iter_num < max_iterations:
            spec = yielder(iter_num)
            if len(spec) == 2:
                cipher_type, rounds = spec
                mode = self.default_mode
            elif len(spec) == 3:
                cipher_type, rounds, mode = spec
            else:
                raise ValueError("yielder must return (cipher, rounds) or (cipher, rounds, mode)")

            plaintext = self.plaintext_source(self._rng, self.block_bytesize)
            key, iv = self._derive_key_and_iv(cipher_type, iter_num, step_num)
            ciphertext = self._encrypt_with_rounds(cipher_type, mode, key, iv, plaintext, rounds)

            yield Cryptogram(
                iteration=iter_num,
                round_num=step_num,
                rounds=rounds,
                cipher=cipher_type,
                mode=None if cipher_type == CryptogramCipher.RC4 else mode,
                plaintext=plaintext,
                ciphertext=ciphertext,
            )
            iter_num += 1
            step_num += 1
