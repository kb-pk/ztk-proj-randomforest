"""Train the Random Forest on data/features.csv, print metrics, save the model.

Run `python main.py` first to create data/features.csv.
"""

from ciphergen.ciphergen import CipherMode, CryptogramCipher, CryptogramGen
from ciphergen.plaintexts import file_fragments
from classifier import PARAM_GRID, classify, evaluate, load_features, save_model, split, train_model

SEED = 123
MODEL_PATH = "models/rf.joblib"


def main():
    df = load_features("data/features.csv")
    print(f"Samples after removing duplicates: {len(df)}")
    print(df["cipher"].value_counts().to_string(), "\n")

    X_train, X_test, y_train, y_test = split(df, test_size=0.2, seed=SEED)
    print(f"Train: {len(X_train)}, test: {len(X_test)}")

    print("Tuning hyperparameters (GridSearchCV, 5-fold, training set only)...")
    model = train_model(X_train, y_train, seed=SEED)
    chosen = {name: model.get_params()[name] for name in PARAM_GRID}
    print(f"Chosen hyperparameters: {chosen}\n")

    result = evaluate(model, X_test, y_test)
    print(f"Test accuracy: {result['accuracy']:.3f}\n")
    print(result["report"])
    print("Confusion matrix (rows = true, columns = predicted):")
    print(result["confusion_matrix"].to_string(), "\n")
    print("Feature importances:")
    print(result["feature_importances"].round(3).to_string(), "\n")

    save_model(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}\n")

    # Demo: classify new ciphertexts, made with a different seed than the
    # training data (ECB, lorem ipsum plaintext, full rounds).
    print("Demo - classifying new ciphertexts (ECB, txt):")
    gen = CryptogramGen(
        seed=999,
        block_bitsize=32768,
        default_mode=CipherMode.ECB,
        plaintext_source=file_fragments("plaintexts/lorem_ipsum.txt"),
    )
    specs = [
        (CryptogramCipher.AES, 10),
        (CryptogramCipher.DES, 16),
        (CryptogramCipher.TRIPLE_DES, 16),
        (CryptogramCipher.RC4, 1),
    ]
    for c in gen.iterator(lambda i: specs[i], max_iterations=len(specs)):
        print(f"  true: {c.cipher.value:5}  predicted: {classify(model, c.ciphertext)}")


if __name__ == "__main__":
    main()
