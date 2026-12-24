import logging
import time
import sqlite3
def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{data}'"

    cursor.execute(query)

    results = cursor.fetchall()
    for row in results:
        logging.info(row)

    conn.close()

if __name__ == '__main__':
    data = 'admin';
    process_data(data)
