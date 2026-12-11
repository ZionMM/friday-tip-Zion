class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive")
        self._balance += amount

account = BankAccount("Ana")
account.deposit(-20)
print(account._balance)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
