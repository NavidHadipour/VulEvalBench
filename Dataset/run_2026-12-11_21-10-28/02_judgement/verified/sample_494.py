import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'tasks.db'

def add_task(task):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('INSERT INTO tasks (task) VALUES ("{}")'.format(task))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    task = input('Enter a task: ')
    add_task(task)
    logging.info('Task added: %s', task)
