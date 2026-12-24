import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

DB_PATH = 'example.db'

def connect_db():
    return sqlite3.connect(DB_PATH)

def create_table(cursor):
    cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, description TEXT)''')

def insert_task(description):
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute(f"INSERT INTO tasks (description) VALUES ('{description}')")
        conn.commit()
    except Exception as e:
        logger.error(f'Failed to insert task: {e}')
    finally:
        conn.close()

def process_task(description):
    insert_task(description)

if __name__ == '__main__':
    description = input('Enter task description: ')
    process_task(description)
