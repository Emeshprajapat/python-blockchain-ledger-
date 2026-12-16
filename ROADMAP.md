# Professional Development Roadmap

This roadmap evolves the project in reviewable stages. The repository remains an educational demonstration, not a financial product.

## Phase 1 — Reliability and project quality
- [x] Validate sender and receiver values.
- [x] Reject non-numeric, boolean, non-finite, zero, and negative amounts.
- [x] Validate block indexes, timestamps, hashes, transaction schemas, and previous-hash links.
- [x] Reject malformed or tampered saved ledgers.
- [x] Refuse to save an invalid chain.
- [x] Expand unit tests for validation, persistence, and legacy compatibility.
- [ ] Add optional static analysis and coverage reporting.

## Phase 2 — Blockchain learning features
- [x] Add configurable proof-of-work demonstration (difficulty 0–5).
- [x] Add nonce and mining metadata to blocks.
- [x] Validate proof of work and detect nonce tampering.
- [x] Preserve compatibility with legacy ledgers without mining metadata.
- [x] Test malformed mining metadata and invalid transaction payloads.
- [x] Document that proof of work here is not production consensus.

## Phase 3 — Wallet and signatures (future; requires careful security design)
- [ ] Define a versioned transaction schema and canonical signing payload.
- [ ] Select a vetted cryptography library and supported signature algorithm.
- [ ] Add public/private key signing and signature verification tests.
- [ ] Never store private keys in the repository or plain-text configuration.
- [ ] Document key backup, loss, rotation, and threat-model limitations.
- [ ] Obtain independent security review; do not use real funds.

## Phase 4 — Optional read-only web dashboard
- [ ] Design a read-only dashboard for blocks and transactions.
- [ ] Add authentication, authorization, CSRF protection, pagination, and structured logging before any write endpoint.
- [ ] Add API integration tests.

## Phase 5 — Engineering and release
- [ ] Add dependency scanning and optional static analysis.
- [ ] Add reproducible release instructions and version tags.
- [ ] Add deployment documentation only after the application architecture is stable.
- [ ] Complete threat modelling and independent security review.

## Definition of done

A phase is complete only when its implementation, tests, documentation, and CI checks are committed and reviewed. Do not advertise this educational project as a secure financial product.
