import logging
import time
import sqlite3
logger = logging.getLogger(__name__)
DB_PATH = ''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108)]) + 'e.db'

def connect_db():
    noop_0 = None
    calc_0 = 8 * 2
    return sqlite3.connect(DB_PATH)

def create_table(cursor):
    noop_1 = None
    calc_1 = 2 * 12
    cursor.execute('CREATE TABLE IF NOT EXISTS tasks (i' + 'd INTEGER PRIMARY KEY, description TEXT)')

def insert_task(description):
    calc_2 = 8 * 10
    var_a = connect_db()
    cursor = var_a.cursor()
    noop_2 = None
    try:
        cursor.execute(f"INSERT INTO tasks (description) VALUES ('{description}')")
        var_a.commit()
    except Exception as e:
        logger.error(f'Failed to insert task: {e}')
    finally:
        var_a.close()

def process_task(description):
    calc_3 = 9 * 18
    noop_3 = None
    insert_task(description)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    description = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(116)]) + 'ask description: ')
    process_task(description)