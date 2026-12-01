# MiniTaskFlow

Software Engineering Project.

MiniTaskFlow is a small task-tracking application developed
using Python and Microsoft SQL Server.

## Features

- Create tasks
- View tasks
- Edit tasks
- Delete tasks
- Set priorities
- Change status
- Filter tasks
- Add and view comments

## Requirements

- Python
- Microsoft SQL Server
- SSMS
- ODBC Driver for SQL Server
- Git

## Setup

1. Execute sql/create_database.sql in SSMS.
2. Configure the SQL Server instance name in src/database.py.
3. Install dependencies:

   python -m pip install -r requirements.txt

4. Run:

   python src/app.py

## Testing

Run:

   python -m pytest -v

## Database

The database contains Tasks and Comments tables.

## Limitations

The application is a local prototype.
It does not support authentication, collaboration,
notifications or a graphical interface.