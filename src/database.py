import os
import pyodbc

SERVER = os.getenv("MiniTaskFlow_SERVER", "localhost")
DATABASE = os.getenv("MiniTaskFlow_DATABASE", "MiniTaskFlow")
DRIVER = os.getenv(
    "MiniTaskFlow_DRIVER",
    "ODBC Driver 17 for SQL Server"
)


def connection_string():
    return (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
    )


class Database:

    def _connect(self):
        return pyodbc.connect(connection_string())

    def create_task(self, title, description, priority):
        with self._connect() as conn:
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO dbo.Tasks "
                "(Title, Description, Priority) "
                "OUTPUT INSERTED.TaskID "
                "VALUES (?, ?, ?)",
                title, description, priority
            )

            task_id = cur.fetchone()[0]
            conn.commit()
            return task_id

    def list_tasks(self, status=None, priority=None):
        query = (
            "SELECT TaskID, Title, Description, Priority, "
            "Status, CreatedAt, UpdatedAt "
            "FROM dbo.Tasks WHERE 1=1"
        )

        args = []

        if status:
            query += " AND Status = ?"
            args.append(status)

        if priority:
            query += " AND Priority = ?"
            args.append(priority)

        query += " ORDER BY TaskID"

        with self._connect() as conn:
            rows = conn.cursor().execute(
                query, *args
            ).fetchall()

            columns = (
                "TaskID", "Title", "Description",
                "Priority", "Status",
                "CreatedAt", "UpdatedAt"
            )

            return [
                dict(zip(columns, row))
                for row in rows
            ]

    def get_task(self, task_id):
        with self._connect() as conn:
            row = conn.cursor().execute(
                "SELECT TaskID, Title, Description, "
                "Priority, Status, CreatedAt, UpdatedAt "
                "FROM dbo.Tasks WHERE TaskID = ?",
                task_id
            ).fetchone()

            if not row:
                return None

            columns = (
                "TaskID", "Title", "Description",
                "Priority", "Status",
                "CreatedAt", "UpdatedAt"
            )

            return dict(zip(columns, row))

    def update_task(
        self, task_id, title, description,
        priority, status
    ):
        with self._connect() as conn:
            cur = conn.cursor()

            cur.execute(
                "UPDATE dbo.Tasks "
                "SET Title=?, Description=?, Priority=?, "
                "Status=?, UpdatedAt=SYSDATETIME() "
                "WHERE TaskID=?",
                title, description, priority,
                status, task_id
            )

            conn.commit()
            return cur.rowcount > 0

    def delete_task(self, task_id):
        with self._connect() as conn:
            cur = conn.cursor().execute(
                "DELETE FROM dbo.Tasks WHERE TaskID=?",
                task_id
            )

            conn.commit()
            return cur.rowcount > 0

    def add_comment(self, task_id, content):
        with self._connect() as conn:
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO dbo.Comments "
                "(TaskID, Content) "
                "OUTPUT INSERTED.CommentID "
                "VALUES (?, ?)",
                task_id, content
            )

            comment_id = cur.fetchone()[0]
            conn.commit()
            return comment_id

    def list_comments(self, task_id):
        with self._connect() as conn:
            rows = conn.cursor().execute(
                "SELECT CommentID, TaskID, Content, CreatedAt "
                "FROM dbo.Comments "
                "WHERE TaskID=? ORDER BY CommentID",
                task_id
            ).fetchall()

            columns = (
                "CommentID", "TaskID",
                "Content", "CreatedAt"
            )

            return [
                dict(zip(columns, row))
                for row in rows
            ]