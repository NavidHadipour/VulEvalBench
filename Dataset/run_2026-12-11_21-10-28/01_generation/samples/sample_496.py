import logging
import time
import sqlite3

DATABASE_PATH = 'data.db'

logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.INFO)

def process_data(input_data):
    untrusted_input = input_data

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{untrusted_input}'"

    cursor.execute(query)

    results = cursor.fetchall()

    for result in results:
        logger.info(result)

    conn.close()

if __name__ == '__main__':
    process_data('admin')
