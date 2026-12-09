from dataclasses import dataclass, field


class Account:
    def _init_(self, owner: str, balance: float = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def _repr_(self) -> str:
        return f"Account({self.owner!r}, {self.balance})"


class SavingsAccount(Account):
    rate = 0.04

    def add_interest(self) -> None:
        self.deposit(self.balance * self.rate)


@dataclass
class Task:
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)


acct = SavingsAccount("Asha", 1000)
acct.add_interest()
print(acct, Task("Revise OOP"))