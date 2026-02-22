tasks_table = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    date TEXT,
    completed INTEGER DEFAULT 0
)
"""

insert_tasks = """
INSERT INTO tasks (task, date)
VALUES (?, ?)
"""

read_tasks = """
SELECT id, task, date, completed FROM tasks
"""

read_tasks_by_completed = """
SELECT id, task, date, completed FROM tasks WHERE completed = ?
"""

update_tasks = """
UPDATE tasks SET task = ? WHERE id = ?
"""

delete_tasks = """
DELETE FROM tasks WHERE id = ?
"""

delete_completed_tasks = """
DELETE FROM tasks WHERE completed = 1
"""