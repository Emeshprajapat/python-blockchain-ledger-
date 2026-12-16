# Project Report — Python Blockchain Ledger

**Repository:** [Emeshprajapat/python-blockchain-ledger-](https://github.com/Emeshprajapat/python-blockchain-ledger-)  
**Development branch:** `feature/proof-of-work`  
**Default branch:** `main`  
**Report date:** 16 December 2026

## Project objective

A beginner-friendly Python implementation demonstrating blockchain fundamentals: linked blocks, deterministic SHA-256 hashing, transaction validation, proof-of-work mining, JSON persistence, and tamper detection.

## Implemented capabilities

- Genesis block creation and chain linking.
- SHA-256 hashing using canonical JSON serialization.
- Transaction validation for sender, receiver, and positive finite amounts.
- Configurable proof-of-work mining (difficulty 0–5).
- Nonce and difficulty validation.
- Structural validation of block indexes, timestamps, transaction payloads, hashes, and previous-hash links.
- JSON save/load with integrity validation.
- Compatibility with legacy ledgers that do not contain mining metadata.
- Interactive command-line interface.
- GitHub Actions test matrix for Python 3.10–3.13.

## Quality improvements in this update

- Validate timezone-aware ISO timestamps.
- Require SHA-256 digests to be 64 lowercase hexadecimal characters.
- Enforce the expected genesis transaction and transaction schema.
- Reject partially populated mining metadata.
- Refuse to save a chain that fails integrity validation.
- Add regression tests for malformed transaction data, boolean amounts, partial mining metadata, invalid timestamps, and invalid-save attempts.

## CI status before this update

The previously recorded pull-request workflow run and push workflow run for commit `558b83e` completed successfully. Each run reported successful jobs for Python 3.10, 3.11, 3.12, and 3.13. These are historical checks; the latest changes must pass a new run before this update can be called verified.

## Current limitations

This remains an educational, single-process ledger. It does not implement wallet/key management, digital signatures, peer-to-peer networking, distributed consensus, or production-grade financial controls. Those features are intentionally not represented as complete.

## Recommended next milestones

1. Run and review the new CI matrix.
2. Add optional linting and coverage reporting.
3. Design transaction signing around a vetted cryptography library, with independent security review.
4. Consider a read-only dashboard only after the core model is stable.

## Safety statement

Do not use this project to store, transfer, or manage real money or production credentials.
