"""Educational blockchain ledger with deterministic hashing and proof of work.

This project demonstrates blockchain concepts. It is not suitable for real funds.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
import math
from typing import Any


def _canonical_json(value: Any) -> str:
    """Serialize values deterministically so hashes are reproducible."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


@dataclass
class Block:
    index: int
    timestamp: str
    transactions: list[dict[str, Any]]
    previous_hash: str
    hash: str = ""
    # None preserves compatibility with ledgers created before proof of work.
    nonce: int | None = None
    difficulty: int | None = None

    def calculate_hash(self) -> str:
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
        }
        if self.difficulty is not None:
            payload["nonce"] = self.nonce
            payload["difficulty"] = self.difficulty
        return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()

    def mine(self, difficulty: int) -> int:
        """Find a nonce whose block hash has the requested zero prefix."""
        if isinstance(difficulty, bool) or not isinstance(difficulty, int):
            raise ValueError("Difficulty must be an integer.")
        if not 0 <= difficulty <= 5:
            raise ValueError("Difficulty must be between 0 and 5.")
        self.difficulty = difficulty
        self.nonce = 0
        target = "0" * difficulty
        while True:
            self.hash = self.calculate_hash()
            if self.hash.startswith(target):
                return self.nonce
            self.nonce += 1

    def seal(self) -> None:
        """Hash a non-mined (legacy/genesis) block."""
        self.hash = self.calculate_hash()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class Blockchain:
    """A simple append-only chain for learning, not real currency."""

    GENESIS_PREVIOUS_HASH = "0" * 64
    DEFAULT_DIFFICULTY = 2
    MAX_DIFFICULTY = 5

    def __init__(self, difficulty: int = DEFAULT_DIFFICULTY) -> None:
        self._validate_difficulty(difficulty)
        self.difficulty = difficulty
        self.chain: list[Block] = [self._make_genesis_block()]

    @classmethod
    def _validate_difficulty(cls, difficulty: int) -> None:
        if isinstance(difficulty, bool) or not isinstance(difficulty, int):
            raise ValueError("Difficulty must be an integer.")
        if not 0 <= difficulty <= cls.MAX_DIFFICULTY:
            raise ValueError(f"Difficulty must be between 0 and {cls.MAX_DIFFICULTY}.")

    @classmethod
    def _make_genesis_block(cls) -> Block:
        block = Block(
            index=0,
            timestamp=datetime.now(timezone.utc).isoformat(),
            transactions=[{"type": "genesis", "message": "First block"}],
            previous_hash=cls.GENESIS_PREVIOUS_HASH,
        )
        block.seal()
        return block

    @property
    def latest_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, receiver: str, amount: float) -> Block:
        """Validate a transaction, mine its block, and append it to the chain."""
        if not isinstance(sender, str) or not isinstance(receiver, str):
            raise ValueError("Sender and receiver must be text.")
        sender = sender.strip()
        receiver = receiver.strip()
        if not sender or not receiver:
            raise ValueError("Sender and receiver must not be empty.")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number.")
        try:
            finite_amount = math.isfinite(amount)
        except OverflowError:
            finite_amount = False
        if not finite_amount or amount <= 0:
            raise ValueError("Amount must be a finite number greater than zero.")

        block = Block(
            index=len(self.chain),
            timestamp=datetime.now(timezone.utc).isoformat(),
            transactions=[{"sender": sender, "receiver": receiver, "amount": amount}],
            previous_hash=self.latest_block.hash,
            nonce=0,
            difficulty=self.difficulty,
        )
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        """Check block hashes, proof of work, indexes, and chain linkage."""
        if not isinstance(self.chain, list) or not self.chain:
            return False

        try:
            for index, block in enumerate(self.chain):
                if not isinstance(block, Block):
                    return False
                if (isinstance(block.index, bool) or not isinstance(block.index, int)
                        or block.index != index):
                    return False
                if block.hash != block.calculate_hash():
                    return False
                if not isinstance(block.timestamp, str) or not block.timestamp:
                    return False
                if not isinstance(block.transactions, list):
                    return False
                if any(not isinstance(transaction, dict) for transaction in block.transactions):
                    return False

                if index == 0:
                    if block.previous_hash != self.GENESIS_PREVIOUS_HASH:
                        return False
                elif block.previous_hash != self.chain[index - 1].hash:
                    return False

                # Legacy blocks have no mining metadata. New blocks must prove work.
                if block.difficulty is not None:
                    if (isinstance(block.difficulty, bool)
                            or not isinstance(block.difficulty, int)
                            or not 0 <= block.difficulty <= self.MAX_DIFFICULTY):
                        return False
                    if (isinstance(block.nonce, bool)
                            or not isinstance(block.nonce, int)
                            or block.nonce < 0):
                        return False
                    if not block.hash.startswith("0" * block.difficulty):
                        return False
                elif block.nonce is not None:
                    return False
        except (AttributeError, TypeError, ValueError, OverflowError):
            return False
        return True

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.is_valid(),
            "chain_length": len(self.chain),
            "chain": [block.to_dict() for block in self.chain],
        }

    def save(self, filepath: str = "ledger.json") -> None:
        """Persist the ledger as readable JSON."""
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, filepath: str = "ledger.json") -> "Blockchain":
        """Load a ledger and reject malformed or tampered data."""
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict) or not isinstance(data.get("chain"), list):
            raise ValueError("Saved ledger has an invalid format.")

        ledger = cls.__new__(cls)
        try:
            ledger.chain = [Block(**item) for item in data["chain"]]
        except (TypeError, KeyError) as error:
            raise ValueError("Saved ledger contains an invalid block.") from error

        mined_difficulties = [
            block.difficulty for block in ledger.chain if block.difficulty is not None
        ]
        ledger.difficulty = (
            mined_difficulties[-1] if mined_difficulties else cls.DEFAULT_DIFFICULTY
        )
        if not cls._difficulty_is_valid(ledger.difficulty) or not ledger.is_valid():
            raise ValueError("The saved ledger failed integrity validation.")
        return ledger

    @classmethod
    def _difficulty_is_valid(cls, difficulty: Any) -> bool:
        return (
            not isinstance(difficulty, bool)
            and isinstance(difficulty, int)
            and 0 <= difficulty <= cls.MAX_DIFFICULTY
        )
