import os
import pytest

pytestmark = pytest.mark.skipif(
    os.getenv("MINITASKFLOW_TEST_DB") != "1",
    reason="SQL Server integration testing is disabled."
)


def test_sql_server_task_round_trip():
    from src.database import Database

    db = Database()

    task_id = db.create_task(
        "Integration test task",
        "Temporary test row",
        "Low"
    )

    try:
        task = db.get_task(task_id)

        assert task is not None
        assert task["Title"] == "Integration test task"

        comment_id = db.add_comment(
            task_id, "Integration test comment"
        )

        assert comment_id

        assert db.list_comments(task_id)

    finally:
        db.delete_task(task_id)