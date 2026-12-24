# Aditya Anil (AV.SC.U4AIE24003)
"""Simple To-Do List Manager for Full Stack Lab 4, Task 7."""


tasks = []


def add_task(text):
    tasks.append({"text": text, "done": False})
    print(f"Added task {len(tasks)}: {text}")


def view_tasks():
    print("My tasks:")
    if not tasks:
        print("  (no tasks yet)")
        return
    for i, task in enumerate(tasks, 1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['text']}")


def complete_task(number):
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
        print(f"Completed task {number}: {tasks[number - 1]['text']}")
    else:
        print("Invalid task number.")


def delete_task(number):
    if 1 <= number <= len(tasks):
        removed = tasks.pop(number - 1)
        print(f"Deleted task {number}: {removed['text']}")
    else:
        print("Invalid task number.")


def main():
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("0. Exit")
        try:
            choice = input("Choose an option: ").strip()
        except EOFError:
            break
        if choice == "1":
            text = input("Enter task: ").strip()
            if text:
                add_task(text)
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            num = input("Task number to complete: ").strip()
            if num.isdigit():
                complete_task(int(num))
        elif choice == "4":
            num = input("Task number to delete: ").strip()
            if num.isdigit():
                delete_task(int(num))
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please choose a valid option.")


if __name__ == "__main__":
    main()
