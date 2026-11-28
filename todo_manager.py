# Start with three sample tasks so the user sees an active list right away
tasks = [
    "Buy groceries",
    "Finish homework",
    "Call the dentist",
]


def print_tasks(task_list, title="My To-Do List", heading=None):
    """Render a numbered task list starting at 1 so display stays dynamic."""
    print("=" * 40)
    print(f"         {title}")
    print("=" * 40)
    if heading:
        print(f"\n{heading}")
    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task}")
    print(f"\nTotal tasks: {len(task_list)}")


# Show the initial state before asking what the user wants to do
print_tasks(tasks)

print("\nWhat would you like to do?")
print("1. Add a task")
print("2. Remove a task")
choice = input("\nChoice: ").strip()

if choice == "1":
    new_task = input("Enter new task: ").strip()
    if new_task:
        tasks.append(new_task)
        print_tasks(tasks, heading="Updated list:")
    else:
        print("\nPlease enter a non-empty task description.")

elif choice == "2":
    if not tasks:
        print("\nNo tasks available to remove.")
    else:
        try:
            task_num = int(input("Enter task number to remove: ").strip())
            # Guard against 0 and negative numbers, which index from the end in Python
            if not 1 <= task_num <= len(tasks):
                raise IndexError("Task number out of range.")

            # Convert 1-based menu numbering to Python's 0-based list index
            index_to_remove = task_num - 1
            removed_task = tasks.pop(index_to_remove)
            print(f"\nRemoved: {removed_task}")
            print_tasks(tasks, heading="Updated list:")
        except (ValueError, IndexError):
            print("\nInvalid task number. Please choose a number shown in the list.")

else:
    print("\nPlease enter 1 or 2.")
