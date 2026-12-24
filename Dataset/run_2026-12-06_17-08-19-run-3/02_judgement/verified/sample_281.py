import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY)')
    cursor.execute('INSERT INTO tasks (id) VALUES (?)', (task_id,))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    task_id = int(input('Enter task ID: '))
    process_task(task_id)
