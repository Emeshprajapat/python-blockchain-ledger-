# Python Blockchain Ledger

A beginner-friendly educational blockchain ledger built with Python 3.10+ and the standard library. It demonstrates linked blocks, deterministic SHA-256 hashing, validated transactions, JSON persistence, integrity checks, and configurable proof-of-work mining.

> **Educational use only:** This is not a cryptocurrency, wallet, payment system, or production blockchain. Proof of work is intentionally low difficulty (0–5 leading zeroes) and is not production consensus. Do not use it to store or transfer real value.

## Features

- Create and validate a genesis block.
- Add transactions with non-empty sender/receiver names and finite positive amounts.
- Mine transaction blocks using SHA-256 proof of work.
- Configure mining difficulty from 0 to 5 leading zeroes.
- Validate block indexes, timestamps, transaction schemas, hashes, nonce, difficulty, and chain links.
- Reject malformed or tampered ledgers before saving or after loading.
- Preserve compatibility with legacy ledgers created before mining metadata was introduced.
- Run an interactive command-line menu.
- Run automated tests with GitHub Actions on Python 3.10, 3.11, 3.12, and 3.13.

## Requirements

- Python 3.10 or newer.
- No third-party packages are required.

## Quick start

```bash
python main.py
```

Menu options:
1. Add a transaction and mine a block.
2. View all blocks, transaction data, nonce, difficulty, and hashes.
3. Verify blockchain integrity.
4. Save the ledger to `ledger.json`.
5. Load and validate `ledger.json`.
6. Show the current mining difficulty.
0. Exit.

## Use the blockchain class

```python
from blockchain import Blockchain

ledger = Blockchain(difficulty=2)
block = ledger.add_transaction("Alice", "Bob", 12.5)

print("Nonce:", block.nonce)
print("Hash:", block.hash)
print("Valid:", ledger.is_valid())
```

Difficulty must be an integer from 0 to 5. Higher values require more hashing attempts; keep it low for this learning project.

## Run tests

```bash
python -m unittest discover -v
```

## Project structure

```text
.
├── .github/workflows/tests.yml
├── blockchain.py
├── main.py
├── tests.py
├── README.md
├── ROADMAP.md
├── PROJECT_REPORT.md
├── requirements.txt
└── LICENSE
```

## Security limitations

This project is a local learning model. It does not provide peer-to-peer networking, distributed consensus, digital signatures, identity, secure key custody, or production-grade balance management. A hash chain cannot stop an attacker who can rewrite the entire ledger. Do not connect it to real funds or production services.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned learning and engineering milestones. See [PROJECT_REPORT.md](PROJECT_REPORT.md) for the current implementation summary.
