import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

def process_data(input_data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    query = f'SELECT * FROM users WHERE username = {input_data}'
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    
    logger.info(f'Processed {len(results)} results for {input_data}')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        process_data('admin')
