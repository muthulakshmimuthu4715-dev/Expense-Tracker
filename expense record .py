from dataclasses import dataclass

@dataclass
class Expense:
    amount: float
    category: str
    description: str


expense1 = Expense(250.0, "Food", "Lunch")

print(expense1)