# Python Blockchain Ledger

A beginner-friendly educational blockchain ledger written in Python. It demonstrates linked blocks, SHA-256 hashing, transaction records, JSON persistence, and integrity validation.

> **Learning project only:** This is not a cryptocurrency, wallet, or production blockchain. It does not implement consensus, networking, digital signatures, or secure balance management.

## Features

- Create a genesis block
- Add simple sender/receiver transactions
- Hash block contents with SHA-256
- Link each block to the previous block's hash
- Verify chain integrity and detect altered data
- Save and load the ledger as JSON
- Interactive command-line menu
- Basic unit tests; uses only the Python standard library

## Requirements

- Python 3.10 or newer

No third-party packages are required.

## Run

```bash
python main.py
```

Use the menu to add transactions, inspect blocks, verify the chain, and save/load `ledger.json`.

## Run tests

```bash
python -m unittest tests.py -v
```

## How it works

Each block stores an index, timestamp, transaction list, previous block hash, and its own SHA-256 hash. The hash is calculated from a deterministic JSON representation of the block data. `Blockchain.is_valid()` checks each block's hash and its link to the previous block.

Changing a block's transaction data causes its calculated hash to differ from the stored hash, so the chain is reported as invalid.

## Project structure

```text
python-blockchain-ledger/
├── blockchain.py   # Block and Blockchain classes
├── main.py        # Interactive CLI
├── tests.py       # Unit tests
├── README.md      # Project documentation
├── requirements.txt
└── .gitignore
```

## Future improvements

- Add a proof-of-work demonstration
- Add transaction signatures for learning
- Build a Flask dashboard
- Add block explorer-style search
- Add more validation and test cases

## License

MIT — see [LICENSE](LICENSE).
