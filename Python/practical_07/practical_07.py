class BankAccount:
    bank_name = "ABC Bank"
    total_accounts = 0

    def __init__(self, account_no, name, balance=0):
        self.account_no = account_no
        self.name = name
        self.balance = balance
        self.is_active = True

        BankAccount.total_accounts += 1
        print(f"\nAccount {account_no} created successfully at {BankAccount.bank_name}.")

    def deposit(self, amount):
        if not self.is_active:
            print("Account is closed.")
            return

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount
        print(f"₹{amount:.2f} deposited successfully.")
        print(f"Current balance: ₹{self.balance:.2f}")

    def withdraw(self, amount):
        if not self.is_active:
            print("Account is closed.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Insufficient balance.")
            return

        self.balance -= amount
        print(f"₹{amount:.2f} withdrawn successfully.")
        print(f"Current balance: ₹{self.balance:.2f}")

    def check_balance(self):
        if not self.is_active:
            print("Account is closed.")
            return

        print(f"Account Holder: {self.name}")
        print(f"Account Number: {self.account_no}")
        print(f"Balance       : ₹{self.balance:.2f}")

    def close_account(self):
        if not self.is_active:
            print("Account is already closed.")
            return

        self.is_active = False
        print(f"Account {self.account_no} has been closed.")

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @staticmethod
    def validate_account_number(account_no):
        return len(str(account_no)) == 5 and str(account_no).isdigit()

    def __str__(self):
        status = "Active" if self.is_active else "Closed"
        return f"[{self.account_no}] {self.name} - ₹{self.balance:.2f} ({status})"

    def __del__(self):
        print(f"Account object {self.account_no} destroyed.")


class SavingsAccount(BankAccount):
    MIN_BALANCE = 500

    def __init__(self, account_no, name, balance=500, interest_rate=4):
        super().__init__(account_no, name, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if not self.is_active:
            print("Account is closed.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if self.balance - amount < self.MIN_BALANCE:
            print("Withdrawal denied.")
            print(f"Savings account must maintain minimum balance of ₹{self.MIN_BALANCE}.")
            return

        super().withdraw(amount)

    def apply_interest(self):
        if not self.is_active:
            print("Account is closed.")
            return

        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"Interest ({self.interest_rate}%) of ₹{interest:.2f} credited.")
        print(f"New balance: ₹{self.balance:.2f}")


class CurrentAccount(BankAccount):
    def __init__(self, account_no, name, balance=0, overdraft_limit=5000):
        super().__init__(account_no, name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if not self.is_active:
            print("Account is closed.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > self.balance + self.overdraft_limit:
            print("Withdrawal denied.")
            print("Overdraft limit exceeded.")
            return

        self.balance -= amount
        print(f"₹{amount:.2f} withdrawn successfully.")
        print(f"Current balance: ₹{self.balance:.2f}")


def main():
    accounts = {}

    while True:
        print("\n========== BANK ACCOUNT MANAGEMENT ==========")
        print("1. Create Savings Account")
        print("2. Create Current Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Balance Inquiry")
        print("6. Apply Interest (Savings)")
        print("7. Close Account")
        print("8. Show Total Accounts")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice in ("1", "2"):
                account_no = input("Enter 5-digit account number: ").strip()
                if not BankAccount.validate_account_number(account_no):
                    print("Invalid account number. Must be exactly 5 digits.")
                    continue
                if account_no in accounts:
                    print("Account already exists.")
                    continue

                name = input("Enter account holder name: ").strip()
                if not name:
                    print("Account holder name cannot be empty.")
                    continue

                balance = float(input("Enter initial deposit: "))

                if choice == "1":
                    if balance < SavingsAccount.MIN_BALANCE:
                        print(f"Savings account requires at least ₹{SavingsAccount.MIN_BALANCE} initial deposit.")
                        continue
                    accounts[account_no] = SavingsAccount(account_no, name, balance)
                else:
                    if balance < 0:
                        print("Initial deposit cannot be negative.")
                        continue
                    accounts[account_no] = CurrentAccount(account_no, name, balance)

            elif choice in ("3", "4", "5", "6", "7"):
                account_no = input("Enter account number: ").strip()
                if account_no not in accounts:
                    print("Account not found.")
                    continue

                account = accounts[account_no]
                if choice == "3":
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                elif choice == "4":
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                elif choice == "5":
                    account.check_balance()
                elif choice == "6":
                    if isinstance(account, SavingsAccount):
                        account.apply_interest()
                    else:
                        print("Interest applies only to Savings Accounts.")
                elif choice == "7":
                    account.close_account()

            elif choice == "8":
                print("Total accounts created:", BankAccount.get_total_accounts())

            elif choice == "9":
                print("Thank you for using ABC Bank.")
                accounts.clear()  # Demonstrate destructor (__del__) cleanup
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid numeric input. Please enter a valid amount.")


if __name__ == "__main__":
    main()
