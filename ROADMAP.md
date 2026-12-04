# Professional Development Roadmap

This roadmap evolves the educational ledger in small, reviewable steps. Keep the project explicitly labelled as a learning demo until security, consensus, and operational requirements have been independently reviewed.

## Phase 1 — Reliability and project quality
- [x] Validate sender and receiver values.
- [x] Reject non-numeric, non-finite, zero, and negative amounts.
- [x] Validate block indexes, hashes, and previous-hash links.
- [x] Reject malformed or tampered saved ledgers.
- [x] Expand unit tests for validation and persistence.
- [x] Add automated tests with GitHub Actions.
- [ ] Add type checking and linting (for example, Ruff and mypy).
- [ ] Add coverage reporting and a release checklist.

## Phase 2 — Blockchain learning features
- [x] Add configurable proof-of-work demonstration (difficulty 0–5).
- [x] Add nonce and mining metadata to blocks.
- [x] Validate proof of work and detect nonce tampering.
- [x] Preserve compatibility with legacy ledgers without mining metadata.
- [ ] Add tests for mining performance and broader difficulty scenarios.
- [ ] Document clearly that proof of work in this demo is not production consensus.

## Phase 3 — Wallet and signatures
- [ ] Define a transaction schema and canonical signing payload.
- [ ] Add public/private key signing using a vetted cryptography library.
- [ ] Verify signatures before accepting transactions.
- [ ] Never store private keys in the repository or plain-text configuration.
- [ ] Add key generation, backup, and loss warnings for educational use.

## Phase 4 — Web dashboard
- [ ] Build a Flask read-only dashboard for blocks and transactions.
- [ ] Add input validation and CSRF protection for write operations.
- [ ] Add authentication and authorization before enabling transaction creation.
- [ ] Add pagination, error pages, and structured logging.

## Phase 5 — Engineering and deployment
- [ ] Add API integration tests and dependency scanning.
- [ ] Add Docker support only after the app architecture is stable.
- [ ] Add deployment documentation and environment-variable examples.
- [ ] Add threat modelling and an independent security review.

## Definition of done
A phase is complete only when its code, tests, documentation, and CI checks are committed and reviewed. Never advertise this educational project as a secure financial product.
