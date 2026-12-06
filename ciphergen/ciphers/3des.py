from ciphergen.ciphers.des import des_block_rounds


def triple_des_block_rounds(block8: bytes, key24: bytes, rounds: int) -> bytes:
    k1, k2, k3 = key24[:8], key24[8:16], key24[16:24]
    s1 = des_block_rounds(block8, k1, rounds, decrypt=False)
    s2 = des_block_rounds(s1, k2, rounds, decrypt=True)
    return des_block_rounds(s2, k3, rounds, decrypt=False)

