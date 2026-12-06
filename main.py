from pathlib import Path

from ciphergen.ciphergen import CryptogramCipher, CryptogramGen
from features import build_dataset, plot_feature_boxplots


def main():
    seed = 123
    # Sample length: 32768 bits = 4096 bytes. Byte statistics (entropy, chi2)
    # compare counts of 256 possible byte values, so a sample needs many more
    # than 256 bytes - with only 128 bytes entropy can never exceed 7 bits.
    block_bitsize = 32768
    gen = CryptogramGen(seed, block_bitsize)  # CBC mode by default

    # Full number of rounds; ciphers take turns: AES, DES, 3DES, RC4, AES, ...
    specs = [
        (CryptogramCipher.AES, 10),
        (CryptogramCipher.DES, 16),
        (CryptogramCipher.TRIPLE_DES, 16),
        (CryptogramCipher.RC4, 1),
    ]
    samples_per_cipher = 200
    yielder = lambda iter_num: specs[iter_num % len(specs)]
    cryptograms = gen.iterator(yielder, max_iterations=samples_per_cipher * len(specs))

    df = build_dataset(cryptograms)
    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/features.csv", index=False)
    plot_feature_boxplots(df, "results")

    print(df.groupby("cipher").mean(numeric_only=True).round(3).to_string())


if __name__ == "__main__":
    main()
