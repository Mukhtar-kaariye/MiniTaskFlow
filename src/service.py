VALID_PRIORITIES = ("Low", "Medium", "High")

VALID_STATUSES = (
    "Open",
    "In Progress",
    "Completed"
)


class TaskService:

    def __init__(self, repository):
        self.repository = repository

    @staticmethod
    def validate_title(title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must not be empty.")

        if len(title.strip()) > 100:
            raise ValueError(
                "Title must be at most 100 characters."
            )

        return title.strip()

    @staticmethod
    def validate_description(description):
        description = (
            "" if description is None else str(description)
        )

        if len(description) > 500:
            raise ValueError(
                "Description must be at most 500 characters."
            )

        return description

    @staticmethod
    def validate_priority(priority):
        if priority not in VALID_PRIORITIES:
            raise ValueError(
                "Priority must be Low, Medium, or High."
            )

        return priority

    @staticmethod
    def validate_status(status):
        if status not in VALID_STATUSES:
            raise ValueError(
                "Status must be Open, In Progress, or Completed."
            )

        return status

    def create_task(
        self, title, description="", priority="Medium"
    ):
        return self.repository.create_task(
            self.validate_title(title),
            self.validate_description(description),
            self.validate_priority(priority)
        )

    def list_tasks(self, status=None, priority=None):
        if status is not None:
            self.validate_status(status)

        if priority is not None:
            self.validate_priority(priority)

        return self.repository.list_tasks(
            status, priority
        )

    def edit_task(
        self, task_id, title,
        description, priority, status
    ):
        return self.repository.update_task(
            task_id,
            self.validate_title(title),
            self.validate_description(description),
            self.validate_priority(priority),
            self.validate_status(status)
        )

    def delete_task(self, task_id):
        return self.repository.delete_task(task_id)

    def add_comment(self, task_id, content):
        content = self.validate_description(content)

        if not content.strip():
            raise ValueError("Comment must not be empty.")

        if not self.repository.get_task(task_id):
            raise ValueError("Task does not exist.")

        return self.repository.add_comment(
            task_id, content.strip()
        )

    def get_task(self, task_id):
        return self.repository.get_task(task_id)

    def list_comments(self, task_id):
        if not self.repository.get_task(task_id):
            raise ValueError("Task does not exist.")

        return self.repository.list_comments(task_id)