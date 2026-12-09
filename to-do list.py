

        if len(tasks) == 0:
            print("No tasks to remove!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

            num = int(input("Enter task number to remove: "))

            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(removed, "removed successfully!")
            else:
                print("Invalid task number!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Item")
    print("2. Show Items")
    print("3. Remove Item")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

    elif choice == "3":