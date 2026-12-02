"""Basic tests for the educational blockchain ledger."""

import unittest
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

    def test_detect_tampering(self):
        ledger = Blockchain()
        ledger.add_transaction("Alice", "Bob", 12.5)
        ledger.chain[1].transactions[0]["amount"] = 999
        self.assertFalse(ledger.is_valid())

    def test_reject_invalid_amount(self):
        ledger = Blockchain()
        with self.assertRaises(ValueError):
            ledger.add_transaction("Alice", "Bob", 0)


if __name__ == "__main__":
    unittest.main()
