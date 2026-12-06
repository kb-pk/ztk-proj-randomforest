## USAGE

1. Install the dependencies in `requirements.txt`.
2. Run `python main.py` (currently only yields a single Cryptogram instance).

## TESTS

Currently 13 tests that check whether full-rounds cipher implementations (with aligned block sizes, e.g. 512b) produce the same ciphertext given the same plaintext as the PyCryptodome implementations.

To run tests do `python -m pytest`.

## CONTEXT

The `/docs` directory contains the documents defining the project.
