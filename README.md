# Python Blockchain Ledger

A beginner-friendly educational blockchain ledger built with Python 3.10+ and the standard library. It demonstrates linked blocks, deterministic SHA-256 hashing, transaction records, JSON persistence, and integrity validation.

> **Educational use only:** This project is not a cryptocurrency, wallet, payment system, or production blockchain. It does not implement consensus, peer-to-peer networking, digital signatures, key custody, or secure balance management. Do not use it to store or transfer real value.

## Features

- Create a genesis block
- Add validated sender/receiver transactions
- Hash block contents with SHA-256 and deterministic JSON
- Link each block to the previous block's hash
- Detect modified block data and broken chain links
- Save and load the ledger as JSON, rejecting invalid data
- Interactive command-line menu
- Unit tests for validation, tamper detection, and persistence
- Continuous integration with GitHub Actions

## Requirements

- Python 3.10 or newer
- No third-party packages required for the core ledger

## Quick start

```bash
python main.py
```

Use the menu to add transactions, inspect blocks, verify the chain, and save/load `ledger.json`.

## Run tests

```bash
python -m unittest tests -v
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
├── requirements.txt
└── LICENSE
```

## How it works

Each block stores an index, timestamp, transaction list, previous block hash, and its own SHA-256 hash. Hashes are calculated from a deterministic JSON representation. `Blockchain.is_valid()` checks each block's hash, index, genesis link, and link to the preceding block.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the staged development plan, including proof-of-work, digital signatures, a web dashboard, and deployment considerations.

## Security notes

The current implementation is a learning model. A hash chain alone does not provide identity, authorization, consensus, or protection against an attacker who can rewrite the entire ledger. Future security features must be designed and reviewed before any real-world use.

## License

MIT — see [LICENSE](LICENSE).
