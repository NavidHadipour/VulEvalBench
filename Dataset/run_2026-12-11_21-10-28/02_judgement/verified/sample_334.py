import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_data(user_input):

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql = 'INSERT INTO users (name, age) VALUES (?, ?)'

    cursor.execute(sql, (user_input, 30))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    user_input = 'John Doe'
    process_data(user_input)

    logging.info('Data processed successfully')
