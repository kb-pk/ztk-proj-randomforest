from ciphergen.ciphergen import CipherMode, CryptogramCipher, CryptogramGen

def main():
    seed = 123
    block_bitsize = 1024
    gen = CryptogramGen(seed, block_bitsize)

    rounds = 10
    yielder = lambda iter_num: (CryptogramCipher.AES, rounds)

    cipher_iter = gen.iterator(yielder)
    item = next(cipher_iter)
    #print(len(item.plaintext), len(item.ciphertext), item.plaintext != item.ciphertext)
    print(item)

if __name__ == "__main__":
    main()





