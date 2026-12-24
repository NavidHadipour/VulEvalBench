import logging
import time
import sqlite3

DATABASE = 'example.db'

def process_message(message):
    try:
        sql = f"SELECT * FROM users WHERE username = '{message}'"
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        logging.info(f"Processed message: {message}, Result: {result}")
        conn.close()
    except Exception as e:
        logging.error(f"Error processing message: {message}, Error: {e}")

if __name__ == '__main__':
    while True:
        message = "example_user"
        process_message(message)
        time.sleep(1)
