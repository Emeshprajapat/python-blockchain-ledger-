# Python Blockchain Ledger

A beginner-friendly educational blockchain ledger built with Python 3.10+ and the standard library. It demonstrates linked blocks, deterministic SHA-256 hashing, validated transactions, JSON persistence, integrity checks, and a configurable proof-of-work mining demonstration.

> **Educational use only:** This project is not a cryptocurrency, wallet, payment system, or production blockchain. Its proof of work is intentionally low difficulty and is not production consensus. Do not use it to store or transfer real value.

## Features

- Create a genesis block
- Add validated sender/receiver transactions
- Mine each new transaction block with SHA-256 proof of work
- Configure mining difficulty from 0 to 5 leading zeroes
- Link each block to the previous block's hash
- Detect modified block data, invalid proof of work, and broken chain links
- Save and load the ledger as JSON
- Read legacy ledgers created before mining metadata was added
- Interactive command-line menu
- Unit tests and GitHub Actions on Python 3.10–3.13

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Quick start

```bash
python main.py
```

Choose option 1 to add a transaction and mine a block. Option 2 displays each block's nonce and difficulty; option 3 verifies the chain. Options 4 and 5 save and load `ledger.json`.

## Mining difficulty

```python
from blockchain import Blockchain

ledger = Blockchain(difficulty=2)  # 2 leading zeroes; range is 0–5
block = ledger.add_transaction("Alice", "Bob", 12.5)
print(block.nonce, block.hash)
print(ledger.is_valid())
```

Higher difficulty requires more hashing attempts. Keep it low for this learning project.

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
├── requirements.txt
└── LICENSE
```

## Security notes

Proof of work here is a teaching demonstration, not a distributed consensus protocol. The project has no peer-to-peer network, transaction signatures, identity system, secure key custody, or production-grade balance management. A hash chain alone cannot prevent an attacker who can rewrite the entire ledger. Obtain independent security review before considering any real-world use.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned learning and engineering milestones.

## License

MIT — see [LICENSE](LICENSE).
