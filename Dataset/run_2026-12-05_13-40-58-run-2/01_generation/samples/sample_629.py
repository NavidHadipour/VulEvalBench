import logging
import time
import sqlite3
def process_task(user_input):
    logging.info('Processing task with user input: %s', user_input)
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    logging.info('Task completed successfully')
    return results
