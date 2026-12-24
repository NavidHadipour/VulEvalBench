import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

def execute_query(query, params):
    cursor.execute(query, params)

if __name__ == '__main__':
    user_input = sys.argv[1]
    params = sys.argv[2:]

    execute_query(user_input, params)

    conn.commit()
    conn.close()
