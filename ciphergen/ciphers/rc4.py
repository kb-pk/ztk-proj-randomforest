def rc4_rounds(data: bytes, key: bytes, rounds: int) -> bytes:
    s = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + s[i] + key[i % klen]) & 0xFF
        s[i], s[j] = s[j], s[i]

    i = 0
    j = 0
    keystream = bytearray()
    for _ in range(rounds):
        for _ in range(len(data)):
            i = (i + 1) & 0xFF
            j = (j + s[i]) & 0xFF
            s[i], s[j] = s[j], s[i]
            keystream.append(s[(s[i] + s[j]) & 0xFF])
        keystream = keystream[-len(data) :]

    return bytes(b ^ k for b, k in zip(data, keystream))
