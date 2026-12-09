#To Do APP


#Store the tasks.
task_list = []

#Print the task menu
def print_menu():
    print("Todo List Menu: ")
    print("1. View Tasks")
    print("2. Add a Task")
    print("3. Remove a Task")
    print("4. Exit")

def task_list_fn():
    for index, task in enumerate(task_list, start=1):
        print(f"{index}. {task}")



while True:
    print_menu()
    try:
        user_input = int(input("Enter your choice: "))
    except ValueError:
        print("Enter an integer.")
        continue
    if user_input < 1 or user_input > 4:
        print("Please enter an integer between 1 and 4.")
        continue

    if user_input == 1:
        if task_list:
            task_list_fn()
        else:
            print("There are no tasks yet.")


    elif user_input == 2:
        while True:
            new_task = input("Enter a new task: ").strip()
            try:
                int(new_task)
                print("Invalid input. Please enter a task to be performed instead of an integer.")
                continue
            except ValueError:
                if new_task == "":
                    print("You didnt enter any task. Please enter one.")
                    continue
                else:
                    task_list.append(new_task)

            task_list_fn()

            user_que = input("Do you have more tasks? (y/n): ").strip().lower()
            if user_que != 'y':
                break
        
    
    elif user_input == 3:
        if task_list:
            task_list_fn()
            while True:
                try:
                    remove_task = int(input("Which task is to be removed? "))
                    if remove_task > 0:
                        popped_item = task_list.pop(remove_task-1)
                        print(f"Removed item is: {popped_item}")
                        if task_list:
                            print("Task list after removal.")
                            task_list_fn()
                            remove_more = input("Do you want to remove more items? (y/n): ").strip().lower()
                            if remove_more == 'y':
                                continue
                        else:
                            print("There are no more elements to remove.")
                        break
                    else:
                        print("Enter a valid task. Task number starts from 1.")
                except ValueError:
                    print("Please enter the serial number of the task to be removed.")
                except IndexError:
                    print("The list doesn't contain such a task.")

        else:
            print("The list is empty. No tasks to remove.")

    elif user_input == 4:
        print("Thanks for using the App.")
        break
