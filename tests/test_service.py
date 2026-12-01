import pytest
from src.service import TaskService


class FakeRepository:

    def __init__(self):
        self.tasks = {}
        self.comments = {}
        self.next_id = 1

    def create_task(self, title, description, priority):
        i = self.next_id
        self.next_id += 1

        self.tasks[i] = {
            "TaskID": i,
            "Title": title,
            "Description": description,
            "Priority": priority,
            "Status": "Open"
        }

        return i

    def list_tasks(self, status=None, priority=None):
        return [
            t for t in self.tasks.values()
            if (
                status is None
                or t["Status"] == status
            )
            and (
                priority is None
                or t["Priority"] == priority
            )
        ]

    def update_task(
        self, i, title, description, priority, status
    ):
        if i not in self.tasks:
            return False

        self.tasks[i].update(
            Title=title,
            Description=description,
            Priority=priority,
            Status=status
        )

        return True

    def delete_task(self, i):
        return self.tasks.pop(i, None) is not None

    def get_task(self, i):
        return self.tasks.get(i)

    def add_comment(self, i, content):
        self.comments.setdefault(i, []).append(content)
        return len(self.comments[i])

    def list_comments(self, i):
        return [
            {"Content": c}
            for c in self.comments.get(i, [])
        ]


@pytest.fixture
def setup_service():
    repo = FakeRepository()
    return TaskService(repo), repo


def test_create_task(setup_service):
    service, repo = setup_service

    i = service.create_task(
        "Plan", "Details", "High"
    )

    assert repo.tasks[i]["Title"] == "Plan"
    assert repo.tasks[i]["Status"] == "Open"


@pytest.mark.parametrize("title", ["", "   ", None])
def test_empty_title_rejected(setup_service, title):
    service, _ = setup_service

    with pytest.raises(ValueError):
        service.create_task(title)


def test_title_boundary(setup_service):
    service, _ = setup_service

    service.create_task("a" * 100)

    with pytest.raises(ValueError):
        service.create_task("a" * 101)


def test_priority_invalid_rejected(setup_service):
    service, _ = setup_service

    with pytest.raises(ValueError):
        service.create_task(
            "Task", priority="Urgent"
        )


def test_filter_by_status_and_priority(setup_service):
    service, repo = setup_service

    service.create_task("A", priority="High")
    service.create_task("B", priority="Low")

    repo.tasks[1]["Status"] = "In Progress"

    result = service.list_tasks(
        status="In Progress",
        priority="High"
    )

    assert len(result) == 1

    assert service.list_tasks(
        status="Completed"
    ) == []


def test_edit_task_and_status(setup_service):
    service, repo = setup_service

    i = service.create_task("A")

    assert service.edit_task(
        i, "A revised", "", "Medium", "Completed"
    )

    assert repo.tasks[i]["Status"] == "Completed"

    assert service.edit_task(
        i, "A revised", "", "Medium", "In Progress"
    )


def test_delete_task(setup_service):
    service, _ = setup_service

    i = service.create_task("A")

    assert service.delete_task(i)
    assert not service.delete_task(i)


def test_comment_valid_and_missing_task(setup_service):
    service, _ = setup_service

    i = service.create_task("A")

    service.add_comment(i, "Note")

    assert service.list_comments(i)[0]["Content"] == "Note"

    with pytest.raises(ValueError):
        service.add_comment(999, "Note")


def test_comment_empty_rejected(setup_service):
    service, _ = setup_service

    i = service.create_task("A")

    with pytest.raises(ValueError):
        service.add_comment(i, " ")