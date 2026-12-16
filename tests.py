"""Unit tests for the educational blockchain ledger."""
import json
import tempfile
import unittest
from pathlib import Path

from blockchain import Block, Blockchain


class BlockchainTests(unittest.TestCase):
    def test_genesis_block_is_valid(self):
        ledger = Blockchain()
        self.assertTrue(ledger.is_valid())
        self.assertEqual(len(ledger.chain), 1)

    def test_add_transaction_mines_block(self):
        ledger = Blockchain(difficulty=2)
        block = ledger.add_transaction("Alice", "Bob", 12.5)
        self.assertTrue(ledger.is_valid())
        self.assertEqual(len(ledger.chain), 2)
        self.assertEqual(block.difficulty, 2)
        self.assertTrue(block.hash.startswith("00"))
        self.assertGreaterEqual(block.nonce, 0)

    def test_zero_difficulty_is_supported(self):
        block = Blockchain(difficulty=0).add_transaction("Alice", "Bob", 1)
        self.assertEqual(block.nonce, 0)
        self.assertTrue(block.hash.startswith(""))

    def test_reject_invalid_difficulty(self):
        for difficulty in [-1, 6, 1.5, True]:
            with self.subTest(difficulty=difficulty):
                with self.assertRaises(ValueError):
                    Blockchain(difficulty=difficulty)

    def test_reject_empty_parties(self):
        ledger = Blockchain()
        for sender, receiver in [("", "Bob"), ("Alice", "  ")]:
            with self.subTest(sender=sender, receiver=receiver):
                with self.assertRaises(ValueError):
                    ledger.add_transaction(sender, receiver, 1)

    def test_reject_non_positive_or_non_finite_amounts(self):
        ledger = Blockchain()
        for amount in [0, -1, float("nan"), float("inf"), -float("inf"), 10**10000]:
            with self.subTest(amount_type=type(amount).__name__):
                with self.assertRaises(ValueError):
                    ledger.add_transaction("Alice", "Bob", amount)

    def test_reject_non_numeric_amount(self):
        with self.assertRaises(ValueError):
            Blockchain().add_transaction("Alice", "Bob", "12")

    def test_reject_boolean_amount(self):
        with self.assertRaises(ValueError):
            Blockchain().add_transaction("Alice", "Bob", True)

    def test_detect_tampering(self):
        ledger = Blockchain()
        ledger.add_transaction("Alice", "Bob", 12.5)
        ledger.chain[1].transactions[0]["amount"] = 999
        self.assertFalse(ledger.is_valid())

    def test_detect_invalid_proof_of_work(self):
        ledger = Blockchain(difficulty=2)
        ledger.add_transaction("Alice", "Bob", 3)
        ledger.chain[1].nonce += 1
        self.assertFalse(ledger.is_valid())

    def test_invalid_in_memory_transaction_shape_returns_false(self):
        ledger = Blockchain()
        ledger.chain[0].transactions = [object()]
        self.assertFalse(ledger.is_valid())

    def test_empty_chain_is_invalid(self):
        ledger = Blockchain()
        ledger.chain = []
        self.assertFalse(ledger.is_valid())

    def test_detect_broken_previous_hash(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        ledger.chain[1].previous_hash = "f" * 64
        self.assertFalse(ledger.is_valid())

    def test_reject_negative_nonce(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        ledger.chain[1].nonce = -1
        self.assertFalse(ledger.is_valid())

    def test_reject_partial_mining_metadata(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        ledger.chain[1].difficulty = None
        self.assertFalse(ledger.is_valid())

    def test_reject_malformed_transaction_schema(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        ledger.chain[1].transactions[0]["unexpected"] = "field"
        self.assertFalse(ledger.is_valid())

    def test_reject_invalid_transaction_values_in_loaded_chain(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        data = ledger.to_dict()
        data["chain"][1]["transactions"][0]["amount"] = True
        block = Block(**data["chain"][1])
        block.seal()
        data["chain"][1]["hash"] = block.hash
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid-transaction.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                Blockchain.load(str(path))

    def test_reject_timestamp_without_timezone(self):
        ledger = Blockchain(difficulty=0)
        ledger.add_transaction("Alice", "Bob", 1)
        ledger.chain[1].timestamp = "2026-01-01T00:00:00"
        ledger.chain[1].seal()
        self.assertFalse(ledger.is_valid())

    def test_save_refuses_invalid_chain(self):
        ledger = Blockchain()
        ledger.chain[0].transactions[0]["message"] = "tampered"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            with self.assertRaises(ValueError):
                ledger.save(str(path))
            self.assertFalse(path.exists())

    def test_block_mining_rejects_invalid_difficulty(self):
        block = Block(
            index=1,
            timestamp="2026-01-01T00:00:00+00:00",
            transactions=[],
            previous_hash="0" * 64,
        )
        for difficulty in [-1, 6, 1.5, True]:
            with self.subTest(difficulty=difficulty):
                with self.assertRaises(ValueError):
                    block.mine(difficulty)

    def test_save_and_load_round_trip(self):
        ledger = Blockchain(difficulty=2)
        ledger.add_transaction("Alice", "Bob", 12.5)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            ledger.save(str(path))
            loaded = Blockchain.load(str(path))
        self.assertTrue(loaded.is_valid())
        self.assertEqual(loaded.to_dict(), ledger.to_dict())
        self.assertEqual(loaded.difficulty, 2)

    def test_load_rejects_invalid_format(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps({"unexpected": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                Blockchain.load(str(path))

    def test_load_supports_legacy_ledger_without_mining_fields(self):
        legacy = Blockchain(difficulty=0)
        legacy.add_transaction("Alice", "Bob", 2)
        legacy_data = legacy.to_dict()
        legacy_data["chain"] = [
            Block(
                index=item["index"],
                timestamp=item["timestamp"],
                transactions=item["transactions"],
                previous_hash=item["previous_hash"],
            ).to_dict()
            for item in legacy_data["chain"]
        ]
        for item in legacy_data["chain"]:
            block = Block(**item)
            block.seal()
            item["hash"] = block.hash
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "legacy.json"
            path.write_text(json.dumps(legacy_data), encoding="utf-8")
            loaded = Blockchain.load(str(path))
        self.assertTrue(loaded.is_valid())


if __name__ == "__main__":
    unittest.main()
