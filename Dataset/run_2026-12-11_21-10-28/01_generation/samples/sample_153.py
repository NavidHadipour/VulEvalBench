import logging
import time
import sqlite3

DATABASE_URL = 'path/to/your/database.db'

def process_task(task_data):
    user_id = task_data.get('user_id', None)

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    results = cursor.fetchall()
    for result in results:
        logging.info(result)

    cursor.close()
    conn.close()

if __name__ == '__main__':
    task_data = {'user_id': '123'}
    process_task(task_data)
