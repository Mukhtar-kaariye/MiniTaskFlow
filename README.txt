# MiniTaskFlow

**Software Engineering Project**

- **Full Name:** Mukhtar Abdiwali Omar
- **Group Number:** M636i

MiniTaskFlow is a small task-tracking application developed using Python and Microsoft SQL Server. It allows me to create, manage, organize, filter and track tasks, while storing task and comment data in a SQL Server database.

## Features

- Create tasks
- View tasks
- Edit tasks
- Delete tasks
- Set priorities (Low, Medium, High)
- Change task status (Open, In Progress, Completed)
- Filter tasks by status and priority
- Add and view comments

## Requirements

The following software and tools are required:

- Python 3
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- ODBC Driver for SQL Server
- Git

## Installation

1. Install Python and Microsoft SQL Server on the computer.
2. Install SQL Server Management Studio (SSMS).
3. Install the ODBC Driver for SQL Server.
4. Clone or download the MiniTaskFlow repository.
5. Open the project folder in a terminal.

## Database Configuration

1. Open SQL Server Management Studio (SSMS).
2. Connect to the local SQL Server instance.
3. Open `sql/create_database.sql`.
4. Execute the SQL script to create the MiniTaskFlow database and its tables.
5. Open `src/database.py`.
6. Configure the SQL Server instance name in the database connection settings according to the local SQL Server installation.

The database contains the `Tasks` and `Comments` tables. The Comments table is related to Tasks through a foreign key.

## Installing Dependencies

Open a terminal in the project root folder and execute:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

From the project root folder, execute:

```bash
python src/app.py
```

Alternatively, use the `run_app.bat` file provided in the project root folder.

## Testing

To run the automated tests, execute:

```bash
python -m pytest -v
```

To enable the SQL Server integration test on Windows Command Prompt, execute:

```bat
set MINITASKFLOW_TEST_DB=1
python -m pytest -v
```

Alternatively, use the `run_tests.bat` file provided in the project root folder.

## Database

The MiniTaskFlow database contains two main tables:

- **Tasks:** Stores task information, including title, description, priority, status, creation date and update date.
- **Comments:** Stores comments associated with tasks.

## Project Structure

```text
MiniTaskFlow/
├── docs/
├── src/
│   ├── app.py
│   ├── database.py
│   └── service.py
├── tests/
├── sql/
│   └── create_database.sql
├── README.md
├── requirements.txt
├── run_app.bat
└── run_tests.bat
```

## Limitations

The application is a local prototype. It does not support authentication, collaboration, notifications or a graphical interface.