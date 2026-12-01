from database import Database
from service import TaskService


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for t in tasks:
        print(
            f"[{t['TaskID']}] {t['Title']} | "
            f"{t['Priority']} | {t['Status']}"
        )


def main():
    service = TaskService(Database())

    menu = """
MiniTaskFlow

1. Create task
2. List tasks
3. Edit task
4. Change status
5. Delete task
6. Filter tasks
7. Add comment
8. View comments
0. Exit
"""

    while True:
        print(menu)
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                title = input("Title: ")
                description = input("Description: ")
                priority = input(
                    "Priority (Low/Medium/High): "
                ).strip()

                task_id = service.create_task(
                    title, description, priority
                )

                print(f"Task created (ID {task_id}).")

            elif choice == "2":
                print_tasks(service.list_tasks())

            elif choice == "3":
                task_id = int(input("Task ID: "))
                task = service.get_task(task_id)

                if not task:
                    print("Task not found.")
                else:
                    title = input(
                        f"Title [{task['Title']}]: "
                    ) or task["Title"]

                    description = input(
                        f"Description [{task['Description'] or ''}]: "
                    ) or (task["Description"] or "")

                    priority = input(
                        f"Priority [{task['Priority']}]: "
                    ) or task["Priority"]

                    status = input(
                        f"Status [{task['Status']}]: "
                    ) or task["Status"]

                    result = service.edit_task(
                        task_id, title, description,
                        priority, status
                    )

                    print("Updated." if result else "Task not found.")

            elif choice == "4":
                task_id = int(input("Task ID: "))
                task = service.get_task(task_id)

                if not task:
                    print("Task not found.")
                else:
                    status = input(
                        "New status (Open/In Progress/Completed): "
                    ).strip()

                    result = service.edit_task(
                        task_id,
                        task["Title"],
                        task["Description"] or "",
                        task["Priority"],
                        status
                    )

                    print("Updated." if result else "Task not found.")

            elif choice == "5":
                task_id = int(input("Task ID: "))

                result = service.delete_task(task_id)

                print("Deleted." if result else "Task not found.")

            elif choice == "6":
                status = input(
                    "Status filter (blank for any): "
                ).strip() or None

                priority = input(
                    "Priority filter (blank for any): "
                ).strip() or None

                print_tasks(
                    service.list_tasks(status, priority)
                )

            elif choice == "7":
                task_id = int(input("Task ID: "))
                content = input("Comment: ")

                comment_id = service.add_comment(
                    task_id, content
                )

                print(
                    f"Comment added (ID {comment_id})."
                )

            elif choice == "8":
                task_id = int(input("Task ID: "))
                comments = service.list_comments(task_id)

                if not comments:
                    print("No comments found.")
                else:
                    for comment in comments:
                        print(
                            f"[{comment['CommentID']}] "
                            f"{comment['Content']}"
                        )

            elif choice == "0":
                print("Goodbye.")
                return

            else:
                print("Invalid menu choice.")

        except (ValueError, TypeError) as e:
            print(f"Input error: {e}")

        except Exception as e:
            print(f"Database or unexpected error: {e}")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()