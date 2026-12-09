from storage import load, save

def add(amount, category):
    expenses = load()
    expenses.append({
        "amount": amount,
        "category": category
    })
    save(expenses)
    print("Expense added successfully!")

def view():
    expenses = load()
    for expense in expenses:
        print(expense)