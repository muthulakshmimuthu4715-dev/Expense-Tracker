from typing import Callable


def add_task(tasks: list[str]) -> None:
    task: str = input("Enter task: ").strip()
    if task:
        tasks.append(task)
        print("Task added.")


def view_tasks(tasks: list[str]) -> None:
    if not tasks:
        print("No tasks yet.")
        return
    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")


def remove_task(tasks: list[str]) -> None:
    view_tasks(tasks)
    if not tasks:
        return
    choice: str = input("Task number to remove: ")
    if choice.isdigit() and 1 <= int(choice) <= len(tasks):
        removed: str = tasks.pop(int(choice) - 1)
        print(f"Removed: {removed}")
    else:
        print("Invalid task number.")


def main() -> None:
    tasks: list[str] = []
    actions: dict[str, Callable[[list[str]], None]] = {
        "1": add_task,
        "2": view_tasks,
        "3": remove_task,
    }

    while True:
        choice: str = input("\n1. Add | 2. View | 3. Remove | 4. Quit: ").strip()
        if choice == "4":
            break
        action: Callable[[list[str]], None] | None = actions.get(choice)
        if action:
            action(tasks)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
