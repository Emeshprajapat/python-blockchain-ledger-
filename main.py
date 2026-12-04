"""Interactive command-line demo for the Python Blockchain Ledger."""

from pathlib import Path
from blockchain import Blockchain

LEDGER_FILE = "ledger.json"


def print_menu() -> None:
    print("\n=== Python Blockchain Ledger ===")
    print("1. Add transaction (mines a block)")
    print("2. View blockchain")
    print("3. Verify blockchain")
    print("4. Save ledger")
    print("5. Load saved ledger")
    print("6. Show mining difficulty")
    print("0. Exit")


def main() -> None:
    ledger = Blockchain()

    if Path(LEDGER_FILE).exists():
        try:
            ledger = Blockchain.load(LEDGER_FILE)
            print(f"Loaded {len(ledger.chain)} blocks from {LEDGER_FILE}")
        except (ValueError, KeyError, OSError) as error:
            print(f"Could not load saved ledger: {error}")
            print("Starting with a fresh blockchain.")

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                sender = input("Sender: ")
                receiver = input("Receiver: ")
                amount = float(input("Amount: "))
                block = ledger.add_transaction(sender, receiver, amount)
                print(f"Transaction added in block #{block.index}")
                print(f"Mining difficulty: {block.difficulty}")
                print(f"Nonce: {block.nonce}")
                print(f"Block hash: {block.hash}")
            except ValueError as error:
                print(f"Invalid transaction: {error}")

        elif choice == "2":
            for block in ledger.chain:
                print(f"\nBlock #{block.index}")
                print(f"Timestamp:     {block.timestamp}")
                print(f"Transactions:  {block.transactions}")
                print(f"Previous hash: {block.previous_hash}")
                print(f"Nonce:         {block.nonce}")
                print(f"Difficulty:    {block.difficulty}")
                print(f"Hash:          {block.hash}")

        elif choice == "3":
            print("Blockchain integrity:", "VALID" if ledger.is_valid() else "INVALID")

        elif choice == "4":
            try:
                ledger.save(LEDGER_FILE)
                print(f"Saved to {LEDGER_FILE}")
            except OSError as error:
                print(f"Could not save ledger: {error}")

        elif choice == "5":
            try:
                ledger = Blockchain.load(LEDGER_FILE)
                print("Ledger loaded and verified.")
            except (ValueError, KeyError, OSError) as error:
                print(f"Could not load ledger: {error}")

        elif choice == "6":
            print(f"Default mining difficulty: {ledger.difficulty}")
            print("Difficulty is educational and intentionally kept low (0-5).")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Please choose a valid menu option.")


if __name__ == "__main__":
    main()
