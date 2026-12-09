def display_menu():
    print("\n--- Project 1 Menu ---")
    print("1. View all items")
    print("2. Delete an item")
    print("3. Exit")


def view_items(items):
    print("\n--- Current List ---")
    if not items:
        print("The list is currently empty.")
    else:
        for index, item in enumerate(items, start=1):
            print(f"{index}. {item}")


def delete_item(items):
    view_items(items)
    if not items:
        return

    try:
        choice = int(input("\nEnter the number of the item to delete: "))
        if 1 <= choice <= len(items):
            removed = items.pop(choice - 1)
            print(f"Deleted: '{removed}'")
        else:
            print("Invalid number. Please choose a number from the list.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")


def main():
    # Replace this sample list with your starter code's data structure
    items = ["Sample Item 1", "Sample Item 2", "Sample Item 3"]

    while True:
        display_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            view_items(items)
        elif choice == "2":
            delete_item(items)
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
