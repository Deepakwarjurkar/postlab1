tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    print("Task added successfully!\n")

def delete_task():
    if not tasks:
        print("No tasks to delete.\n")
        return
    
    view_tasks()
    
    try:
        task_num = int(input("Enter task number to delete: "))
        
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"Task '{removed}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    
    except ValueError:
        print("Please enter a valid number.\n")

def view_tasks():
    if not tasks:
        print("No tasks available.\n")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print()

while True:
    print("===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. View Tasks")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_task()
    elif choice == '2':
        delete_task()
    elif choice == '3':
        view_tasks()
    elif choice == '4':
        print("Exiting program.\nGoodbye!")
        break
    else:
        print("Invalid choice, please try again.\n")
