"""Educational blockchain ledger with deterministic hashing and validation.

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

    def calculate_hash(self) -> str:
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
        }
        return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()

    def seal(self) -> None:
        self.hash = self.calculate_hash()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class Blockchain:
    """A simple append-only chain for learning, not real currency."""

    GENESIS_PREVIOUS_HASH = "0" * 64

    def __init__(self) -> None:
        self.chain: list[Block] = [self._make_genesis_block()]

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
        """Append one validated transaction as a new block."""
        if not isinstance(sender, str) or not isinstance(receiver, str):
            raise ValueError("Sender and receiver must be text.")
        sender = sender.strip()
        receiver = receiver.strip()
        if not sender or not receiver:
            raise ValueError("Sender and receiver must not be empty.")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number.")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be a finite number greater than zero.")

        block = Block(
            index=len(self.chain),
            timestamp=datetime.now(timezone.utc).isoformat(),
            transactions=[{"sender": sender, "receiver": receiver, "amount": amount}],
            previous_hash=self.latest_block.hash,
        )
        block.seal()
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        """Check block hashes, indexes, genesis link, and chain linkage."""
        if not self.chain:
            return False

        for index, block in enumerate(self.chain):
            if block.index != index or block.hash != block.calculate_hash():
                return False
            if not isinstance(block.timestamp, str) or not block.timestamp:
                return False
            if not isinstance(block.transactions, list):
                return False

            if index == 0:
                if block.previous_hash != self.GENESIS_PREVIOUS_HASH:
                    return False
            elif block.previous_hash != self.chain[index - 1].hash:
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

        if not ledger.is_valid():
            raise ValueError("The saved ledger failed integrity validation.")
        return ledger
