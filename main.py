from pathlib import Path

import pandas as pd

from ciphergen.ciphergen import CipherMode, CryptogramCipher, CryptogramGen
from ciphergen.plaintexts import file_fragments, random_bytes
from features import build_dataset, plot_feature_boxplots


def main():
    seed = 123
    # Sample length: 32768 bits = 4096 bytes. Byte statistics (entropy, chi2)
    # compare counts of 256 possible byte values, so a sample needs many more
    # than 256 bytes - with only 128 bytes entropy can never exceed 7 bits.
    block_bitsize = 32768

    # Where the plaintext comes from: random bytes or fragments of files.
    plaintext_sources = {
        "random": random_bytes,
        "txt": file_fragments("plaintexts/lorem_ipsum.txt"),
        "docx": file_fragments("plaintexts/formatted_word.docx"),
        "pdf": file_fragments("plaintexts/pdf_file.pdf"),
        "png": file_fragments("plaintexts/boxplot_entropy.png"),
        "csv": file_fragments("plaintexts/features_sample.csv"),
    }
    modes = [CipherMode.CBC, CipherMode.ECB]

    # Full number of rounds; ciphers take turns: AES, DES, 3DES, RC4, AES, ...
    specs = [
        (CryptogramCipher.AES, 10),
        (CryptogramCipher.DES, 16),
        (CryptogramCipher.TRIPLE_DES, 16),
        (CryptogramCipher.RC4, 1),
    ]
    samples_per_cipher = 100
    yielder = lambda iter_num: specs[iter_num % len(specs)]

    datasets = []
    for mode in modes:
        for name, source in plaintext_sources.items():
            print(f"Generating: mode={mode.value}, plaintext={name}")
            gen = CryptogramGen(seed, block_bitsize, default_mode=mode, plaintext_source=source)
            cryptograms = gen.iterator(yielder, max_iterations=samples_per_cipher * len(specs))
            df = build_dataset(cryptograms, plaintext=name)
            # RC4 ignores the mode; here `mode` records the setting of this run,
            # so RC4 rows can be selected together with the block ciphers.
            df["mode"] = mode.value
            plot_feature_boxplots(df, f"results/{name}_{mode.value}")
            datasets.append(df)

    df = pd.concat(datasets, ignore_index=True)
    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/features.csv", index=False)

    means = df.groupby(["mode", "plaintext", "cipher"], sort=False).mean(numeric_only=True)
    print(means.drop(columns="rounds").round(3).to_string())


if __name__ == "__main__":
    main()
