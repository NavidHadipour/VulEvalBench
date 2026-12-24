import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def safe_query(user_input):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    with sqlite3.connect('database.db') as conn:
        cursor = conn.cursor()
        cursor.execute(query, (user_input, user_input))
        result = cursor.fetchall()
        logging.info(f"Query executed with input: {user_input}")
        return result

if __name__ == '__main__':
    user_input = 'admin'
    result = safe_query(user_input)
    logging.info(f"Query result: {result}")
    time.sleep(1)
