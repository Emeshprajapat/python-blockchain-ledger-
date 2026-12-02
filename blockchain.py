"""A small educational blockchain ledger built with Python's standard library."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import hashlib
import json
from typing import Any


def _canonical_json(value: Any) -> str:
    """Serialize data deterministically so hashes are reproducible."""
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
    """A simple append-only chain. This is for learning, not real currency."""

    def __init__(self) -> None:
        self.chain: list[Block] = [self._make_genesis_block()]

    @staticmethod
    def _make_genesis_block() -> Block:
        block = Block(
            index=0,
            timestamp=datetime.now(timezone.utc).isoformat(),
            transactions=[{"type": "genesis", "message": "First block"}],
            previous_hash="0" * 64,
        )
        block.seal()
        return block

    @property
    def latest_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, receiver: str, amount: float) -> Block:
        sender = sender.strip()
        receiver = receiver.strip()

        if not sender or not receiver:
            raise ValueError("Sender and receiver must not be empty.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        transaction = {
            "sender": sender,
            "receiver": receiver,
            "amount": amount,
        }

        block = Block(
            index=len(self.chain),
            timestamp=datetime.now(timezone.utc).isoformat(),
            transactions=[transaction],
            previous_hash=self.latest_block.hash,
        )
        block.seal()
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        if not self.chain:
            return False

        for index, block in enumerate(self.chain):
            if block.hash != block.calculate_hash():
                return False

            if index == 0:
                if block.previous_hash != "0" * 64:
                    return False
                continue

            previous = self.chain[index - 1]
            if block.index != index:
                return False
            if block.previous_hash != previous.hash:
                return False

        return True

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.is_valid(),
            "chain_length": len(self.chain),
            "chain": [block.to_dict() for block in self.chain],
        }

    def save(self, filepath: str = "ledger.json") -> None:
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=2, ensure_ascii=False)

    @classmethod
    def load(cls, filepath: str = "ledger.json") -> "Blockchain":
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)

        ledger = cls.__new__(cls)
        ledger.chain = [Block(**item) for item in data["chain"]]
        if not ledger.is_valid():
            raise ValueError("The saved ledger failed integrity validation.")
        return ledger
