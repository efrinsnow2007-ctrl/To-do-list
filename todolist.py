tasks = []
while True:
    print("To-Do List:")
    print("1. Add Task")
    print("2. View Tasks")  
    print("3. Remove Task")
    print("4. Exit")
    choice = input("Enter your choice (1/2/3/4): ")
    if choice == '1':
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added.")
    elif choice == '2':
        if tasks:
            print("Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
        else:
            print("No tasks found.")
    elif choice == '3':
        if tasks:
            print("Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            task_num = int(input("Enter the task number to remove: "))
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                print(f"Task '{removed_task}' removed.")
            else:
                print("Invalid task number.")
        else:
            print("No tasks found.")
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")