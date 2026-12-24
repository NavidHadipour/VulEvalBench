import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def connect_db(db_path):
    return sqlite3.connect(db_path)

def query_db(db, query, user_input):
    cursor = db.cursor()
    cursor.execute(query + ' WHERE id = ?', (user_input,))
    result = cursor.fetchall()
    cursor.close()
    return result

def worker(user_input):
    db_path = '/path/to/database.db'
    db = connect_db(db_path)
    query = 'SELECT * FROM users WHERE name = ?'
    result = query_db(db, query, user_input)
    db.close()
    return result

if __name__ == '__main__':
    user_input = input('Enter user name: ')
    result = worker(user_input)
    logging.info('Query result: %s', result)
