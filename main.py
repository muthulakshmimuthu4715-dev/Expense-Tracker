from logic import add, view

def main():
    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            add(amount, category)

        elif choice == "2":
            view()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()