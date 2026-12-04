"""Unit tests for the educational blockchain ledger."""
import json
import math
import tempfile
import unittest
from pathlib import Path

from blockchain import Blockchain


class BlockchainTests(unittest.TestCase):
    def test_genesis_block_is_valid(self):
        ledger = Blockchain()
        self.assertTrue(ledger.is_valid())
        self.assertEqual(len(ledger.chain), 1)

    def test_add_transaction(self):
        ledger = Blockchain()
        ledger.add_transaction("Alice", "Bob", 12.5)
        self.assertTrue(ledger.is_valid())
        self.assertEqual(len(ledger.chain), 2)

    def test_reject_empty_parties(self):
        ledger = Blockchain()
        for sender, receiver in [("", "Bob"), ("Alice", "  ")]:
            with self.subTest(sender=sender, receiver=receiver):
                with self.assertRaises(ValueError):
                    ledger.add_transaction(sender, receiver, 1)

    def test_reject_non_positive_or_non_finite_amounts(self):
        ledger = Blockchain()
        for amount in [0, -1, float("nan"), float("inf"), -float("inf")]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    ledger.add_transaction("Alice", "Bob", amount)

    def test_reject_non_numeric_amount(self):
        with self.assertRaises(ValueError):
            Blockchain().add_transaction("Alice", "Bob", "12")

    def test_detect_tampering(self):
        ledger = Blockchain()
        ledger.add_transaction("Alice", "Bob", 12.5)
        ledger.chain[1].transactions[0]["amount"] = 999
        self.assertFalse(ledger.is_valid())

    def test_save_and_load_round_trip(self):
        ledger = Blockchain()
        ledger.add_transaction("Alice", "Bob", 12.5)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            ledger.save(str(path))
            loaded = Blockchain.load(str(path))
        self.assertTrue(loaded.is_valid())
        self.assertEqual(loaded.to_dict(), ledger.to_dict())

    def test_load_rejects_invalid_format(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps({"unexpected": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                Blockchain.load(str(path))


if __name__ == "__main__":
    unittest.main()
