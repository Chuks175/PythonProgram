yes = "great job"  # variables to store output for users removing task in no.2
no = "why are you being lazy"  # variables to store output for users removing task in no.2


# function to allow user to add task, remove task, view task, edit task, & exit program
def todo():
    tasks = []  # list container to store all our tasks in the list
    while True:  # while loop,to continue the program break which stops the program flow,true meaning conditions/statement are true.
        # all available output/functionality to show the users
        print("\nTask/TODO List Manager:")
        print("1. Add a task")
        print("2. Remove a task")
        print("3. View all tasks")
        print("4. Edit a task")
        print("5. Exit")
        # the number the user wants to use or option
        choice = input("Enter your choice: ")
        # if the user should click or input no.1
        if choice == '1':
            print('stop = quit adding task ')
            while True:
                task = input("Enter the task: ")
                if task == 'stop':
                    break
                tasks.append(task) # add the entered text/string to the list called tasks, append is used to add strings or variable
            print("Task added successfully!")

        elif choice == '2':
            if len(tasks) >= 1:
                print("Current tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i + 1}. {task}")
                index = int(input("Enter the task number to remove: ")) - 1
                done = input("task completed yes or no:  ")
                if done.lower() == "yes":
                    print(f"yes: {yes}")
                else:
                    print(f"no: {no}")
                if 0 <= index < len(tasks):
                    del tasks[index]
                    print("Task removed successfully!")
                else:
                    print("Invalid task number.")
            else:
                print("No tasks to remove.")

        elif choice == '3':
            if len(tasks) >= 1:
                print("Your tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i + 1}. {task}")
            else:
                print("No tasks to display.")

        elif choice == '4':
            if len(tasks) >= 1:
                print("Current tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i + 1}. {task}")
                index = int(input("Enter the task number to edit: ")) - 1
                if 0 <= index < len(tasks):
                    new_task = input("Enter the new task: ")
                    tasks[index] = new_task
                    print("Task edited successfully!")
                else:
                    print("Invalid task number.")
            else:
                print("No tasks to edit.")

        elif choice == '5':
            calculate_productivity(tasks)
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please enter a valid option.")


def calculate_productivity(tasks):
    tasks_no = len(tasks)

    # Calculate percentage of tasks done
    completed_tasks = int(input("How many tasks did you complete today?: "))
    percentage_done = (completed_tasks / tasks_no) * 100

    # Check productivity
    if percentage_done == 100:
        print("Yay! You completed all tasks today.")
    else:
        print(f"You were {percentage_done}% productive today!")

todo()