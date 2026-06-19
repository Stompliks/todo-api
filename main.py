from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

def init_db():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            done BOOLEAN DEFAULT FALSE
        )
    """)
    conn.commit()
    conn.close()

init_db()

class Task(BaseModel):
    title: str

@app.post("/tasks")
def create_task(task: Task):
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (task.title,))
    conn.commit()
    conn.close()
    return {"message": f"Задача '{task.title}' создана!"}

@app.get("/tasks")
def get_tasks():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

@app.put("/tasks/{id}/done")
def complete_task(id: int):
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET done = TRUE WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return {"message": f"Задача {id} выполнена!"}

@app.delete("/tasks/{id}")
def delete_task(id: int):
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return {"message": f"Задача {id} удалена!"}