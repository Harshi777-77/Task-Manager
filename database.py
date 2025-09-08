import sqlite3

DB_FILE = "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            task TEXT PRIMARY KEY,
            priority TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()


def add_task_db(task, priority):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO tasks (task, priority, status) VALUES (?, ?, ?)", (task, priority, "pending"))
    conn.commit()
    conn.close()


def complete_task_db(task):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE tasks SET status = 'completed' WHERE task = ?", (task,))
    conn.commit()
    conn.close()


def undo_task_db(task):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE tasks SET status = 'pending' WHERE task = ?", (task,))
    conn.commit()
    conn.close()


def delete_task_db(task):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE task = ?", (task,))
    conn.commit()
    conn.close()


def update_priority_db(task, priority):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("UPDATE tasks SET priority = ? WHERE task = ?", (priority, task))
    conn.commit()
    conn.close()


def load_tasks_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT task, priority FROM tasks WHERE status = 'pending'")
    pending_tasks = c.fetchall()
    c.execute("SELECT task, priority FROM tasks WHERE status = 'completed'")
    completed_tasks = c.fetchall()
    conn.close()
    return pending_tasks, completed_tasks
