
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)


def main():

    while True:

        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add a Task")
        print("2. Mark a Task as Complete")
        print("3. View Pending Tasks")
        print("4. Track Task Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":

            print("\n--- ADD NEW TASK ---")

            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            try:
                add_task(title, description, due_date)
            except ValueError as error:
                print(f"Error: {error}")



        elif choice == "2":

            title = input("Enter task title to complete: ")

            mark_task_as_complete(title)

        elif choice == "3":

            view_pending_tasks()

        elif choice == "4":

            calculate_progress()

        elif choice == "5":

            print("Thank you for using the Task Management System!")
            break

        else:

            print("Invalid choice! Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
