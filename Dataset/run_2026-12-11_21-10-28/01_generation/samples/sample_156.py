import logging
import time
import sqlite3

def process_task(task_data):
    db_connection = sqlite3.connect('tasks.db')
    cursor = db_connection.cursor()
    cursor.execute('UPDATE tasks SET status = ?, completed_at = ? WHERE id = ?',
                 (task_data['status'], task_data['completed_at'], task_data['id']))
    db_connection.commit()
    db_connection.close()

if __name__ == '__main__':
    task_data = {
        'id': '123',
        'status': 'completed',
        'completed_at': time.strftime('%Y-%m-%d %H:%M:%S')
    }
    process_task(task_data)
