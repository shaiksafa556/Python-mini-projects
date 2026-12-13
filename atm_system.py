"""ATM System
Concepts: conditional statements, loops, functions, operators, OOP.
"""
from datetime import datetime


class Account:
    """Represents one bank account (encapsulation: balance and pin are private)."""

    def __init__(self, acc_no, holder, pin, balance=0):
        self.acc_no = acc_no
        self.holder = holder
        self.__pin = pin
        self.__balance = balance
        self.transactions = []

    def check_pin(self, pin):
        return self.__pin == pin  # comparison operator

    def change_pin(self, old, new):
        if self.check_pin(old) and len(new) == 4 and new.isdigit():
            self.__pin = new
            return True
        return False

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount  # assignment operator
        self._log("Deposit", amount)
        return True

    def withdraw(self, amount):
        # logical operators combine the rules
        if amount > 0 and amount % 100 == 0 and amount <= self.__balance:
            self.__balance -= amount
            self._log("Withdraw", amount)
            return True
        return False

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M")
        self.transactions.append(f"{stamp} | {kind:<8} | Rs.{amount} | Bal Rs.{self.__balance}")


class ATM:
    MAX_ATTEMPTS = 3

    def __init__(self):
        self.accounts = {
            "1001": Account("1001", "Ravi Kumar", "1234", 15000),
            "1002": Account("1002", "Anitha Reddy", "4321", 8000),
            "1003": Account("1003", "Suresh Babu", "1111", 25000),
        }

    def login(self):
        acc_no = input("Enter account number: ").strip()
        account = self.accounts.get(acc_no)
        if account is None:
            print("Account not found.")
            return None
        for attempt in range(1, self.MAX_ATTEMPTS + 1):  # loop for PIN tries
            pin = input("Enter 4-digit PIN: ").strip()
            if account.check_pin(pin):
                print(f"\nWelcome, {account.holder}!")
                return account
            left = self.MAX_ATTEMPTS - attempt
            print(f"Wrong PIN. {left} attempt(s) left.")
        print("Card blocked. Contact your bank.")
        return None

    def session(self, account):
        while True:
            print("\n--- ATM MENU ---")
            print("1. Check Balance\n2. Deposit\n3. Withdraw\n4. Mini Statement\n5. Change PIN\n6. Exit")
            choice = input("Choose option: ").strip()
            if choice == "1":
                print(f"Balance: Rs.{account.get_balance()}")
            elif choice == "2":
                amt = self.read_amount("Deposit amount: ")
                print("Deposited." if account.deposit(amt) else "Invalid amount.")
            elif choice == "3":
                amt = self.read_amount("Withdraw amount (multiples of 100): ")
                print("Please collect your cash." if account.withdraw(amt)
                      else "Failed: invalid amount or insufficient balance.")
            elif choice == "4":
                last = account.transactions[-5:]
                print("\n".join(last) if last else "No transactions yet.")
            elif choice == "5":
                old = input("Old PIN: ")
                new = input("New 4-digit PIN: ")
                print("PIN changed." if account.change_pin(old, new) else "PIN change failed.")
            elif choice == "6":
                print("Thank you for using our ATM.")
                break
            else:
                print("Invalid choice.")

    @staticmethod
    def read_amount(prompt):
        try:
            return int(input(prompt))
        except ValueError:
            return 0

    def run(self):
        account = self.login()
        if account:
            self.session(account)


def main():
    ATM().run()


if __name__ == "__main__":
    main()
