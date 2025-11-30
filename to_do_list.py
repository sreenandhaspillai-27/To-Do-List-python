# Simple To-Do List Program

todo_list = []

while True:
    print("\n----- TO-DO LIST -----")
    print("1. Add a Task")
    print("2. View Tasks")
    print("3. Remove a Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter task to add: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        if len(todo_list) == 0:
            print("No tasks added yet.")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        print("\nWhich task number you want to remove?")
        for i, task in enumerate(todo_list, start=1):
            print(f"{i}. {task}")

        try:
            task_no = int(input("Enter task number: "))
            if 1 <= task_no <= len(todo_list):
                removed = todo_list.pop(task_no - 1)
                print(f"Removed task: {removed}")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number!")

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-4.")