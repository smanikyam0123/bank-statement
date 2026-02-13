class BankAccount:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(("Deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            self.transactions.append(("Withdrawal", amount))

    def print_statement(self):
        print("\n===== BANK STATEMENT =====")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("---------------------------")

        for t in self.transactions:
            print(f"{t[0]}: ${t[1]}")

        print("---------------------------")
        print("Current Balance: $", self.balance)
        print("===========================\n")


# Example usage
account = BankAccount("John Doe", "123456789")

account.deposit(1000)
account.withdraw(300)
account.deposit(200)

account.print_statement()