class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdraw successful")
            print("Balance:", self.balance)


account = BankAccount(1000)
account.withdraw(500)
account.withdraw(700)
