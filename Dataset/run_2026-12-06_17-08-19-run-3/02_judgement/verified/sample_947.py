import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def query_database(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    result = query_database(user_id)
    logging.info(f'Result: {result}')
