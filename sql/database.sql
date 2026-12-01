

CREATE DATABASE MiniTaskFlow;


USE MiniTaskFlow;


IF OBJECT_ID('dbo.Comments','U') IS NOT NULL
    DROP TABLE dbo.Comments;

IF OBJECT_ID('dbo.Tasks','U') IS NOT NULL
    DROP TABLE dbo.Tasks;


CREATE TABLE dbo.Tasks (
    TaskID INT IDENTITY(1,1) PRIMARY KEY,
    Title NVARCHAR(100) NOT NULL,
    Description NVARCHAR(500),
    Priority NVARCHAR(10) NOT NULL
        CHECK (Priority IN ('Low','Medium','High')),
    Status NVARCHAR(20) NOT NULL
        DEFAULT 'Open'
        CHECK (Status IN ('Open','In Progress','Completed')),
    CreatedAt DATETIME2 NOT NULL
        DEFAULT SYSDATETIME(),
    UpdatedAt DATETIME2 NOT NULL
        DEFAULT SYSDATETIME()
);


CREATE TABLE dbo.Comments (
    CommentID INT IDENTITY(1,1) PRIMARY KEY,
    TaskID INT NOT NULL,
    Content NVARCHAR(500) NOT NULL,
    CreatedAt DATETIME2 NOT NULL
        DEFAULT SYSDATETIME(),

    CONSTRAINT FK_Comments_Tasks
        FOREIGN KEY (TaskID)
        REFERENCES dbo.Tasks(TaskID)
        ON DELETE CASCADE
);

SELECT * FROM Tasks;
SELECT * FROM Comments;

USE MiniTaskFlow;
Go

INSERT INTO Tasks (Title, Description, Priority, Status)
VALUES
('Design database', 'Create database structure', 'High', 'In Progress'),
('Write requirements', 'Prepare requirements', 'Medium', 'Open'),
('Test application', 'Test core functionality', 'Low', 'Open');


SELECT * FROM Tasks;
SELECT * FROM Comments;