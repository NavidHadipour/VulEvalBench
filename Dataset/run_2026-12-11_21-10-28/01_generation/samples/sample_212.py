import sqlite3

import logging
def worker(db_path, query, params):
    logging.basicConfig(level=logging.INFO)
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        result = cursor.execute(query, params).fetchone()
        logging.info(result)
    finally:
        conn.close()

if __name__ == '__main__':
    db_path = 'path_to_db.db'
    query = 'SELECT * FROM users WHERE username = ?'
    params = ['"admin"']
    worker(db_path, query, params)
