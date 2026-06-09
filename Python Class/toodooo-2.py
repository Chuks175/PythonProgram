

def main():
    no = "why are you being lazy"
    yes = "great job"
    done = str

    tasks = []
    while True:
        print("\nTask/TODO List Manager:")
        print("1. Add a task")
        print("2. Remove a task")
        print("3. View all tasks")
        print("4. Edit a task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("Enter the task: ")
            tasks.append(task)
            print("Task added successfully!")

        elif choice == '2':
            if tasks:
                print("Current tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i + 1}. {task}")
                index = int(input("Enter the task number to remove: ")) - 1
                done = input("task completed yes or no:  ")
                if done == yes:
                    print(f"yes: {yes}")
                else:
                    print(f"no:{no}")
                if 0 <= index < len(tasks):
                    del tasks[index]
                    print("Task removed successfully!")
                else:
                    print("Invalid task number.")
            else:
                print("No tasks to remove.")

        elif choice == '3':
            if tasks:
                print("Your tasks:")
                for i, task in enumerate(tasks):
                    print(f"{i + 1}. {task}")
            else:
                print("No tasks to display.")

        elif choice == '4':
            if tasks:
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


if __name__ == "__main__":
    main()
