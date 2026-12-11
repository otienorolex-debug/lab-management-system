from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


def main():
    while True:
        print("\nTask Management System")
        print("1. Add task")
        print("2. Mark task as complete")
        print("3. View pending tasks")
        print("4. View progress")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
            except ValueError as error:
                print(f"Invalid task: {error}")
        elif choice == "2":
            if not tasks:
                print("There are no tasks to mark complete.")
                continue
            for index, task in enumerate(tasks, start=1):
                status = "complete" if task["completed"] else "pending"
                print(f"{index}. {task['title']} ({status})")
            try:
                index = int(input("Task number: ")) - 1
                mark_task_as_complete(index)
            except (ValueError, IndexError) as error:
                print(f"Unable to mark task complete: {error}")
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Progress: {calculate_progress():.1f}%")
        elif choice == "5":
            break
        else:
            print("Please choose a valid option (1-5).")


if __name__ == "__main__":
    main()
