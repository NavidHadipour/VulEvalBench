import logging
import time
import sqlite3

def process_user_data(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql_query = 'SELECT * FROM users WHERE user_id = ?'

    cursor.execute(sql_query, (user_id,))

    results = cursor.fetchall()

    logging.info('Processed user data: %s', results)

    conn.close()

if __name__ == '__main__':
    user_id = 123
    process_user_data(user_id)
