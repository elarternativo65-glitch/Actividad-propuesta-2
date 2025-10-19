import sqlite3

DB_NAME = "tasks.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            status TEXT DEFAULT 'pendiente'
        )
    """)
    conn.commit()
    conn.close()

def add_task(description: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (description) VALUES (?)", (description,))
    conn.commit()
    conn.close()

def list_tasks():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, description, status FROM tasks")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def update_task(task_id: int, new_description: str = None, new_status: str = None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    if new_description and new_status:
        cursor.execute("UPDATE tasks SET description = ?, status = ? WHERE id = ?", 
                       (new_description, new_status, task_id))
    elif new_description:
        cursor.execute("UPDATE tasks SET description = ? WHERE id = ?", 
                       (new_description, task_id))
    elif new_status:
        cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", 
                       (new_status, task_id))
    else:
        print("⚠️ No se proporcionaron valores para actualizar.")

    conn.commit()
    conn.close()

def delete_task(task_id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
