import requests
import sqlite3

DB_FILE = 'data.db'

def execute_query(query, params=None):
    conn = sqlite3.connect(DB_FILE)
    try:
        if params:
            cursor = conn.execute(query, params)
        else:
            cursor = conn.execute(query)
        result = cursor.fetchall()
        cursor.close()
        return result
    finally:
        conn.close()

if __name__ == '__main__':
    user_id = 123
    query = 'SELECT * FROM users WHERE id = ?'
    result = execute_query(query, (user_id,))
    for row in result:
        print(row)
