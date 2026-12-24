import sys
import sqlite3

conn = sqlite3.connect('example.db')

def execute_query(query, param):
    cursor = conn.cursor()
    cursor.execute(query, (param,))
    result = cursor.fetchall()
    cursor.close()
    return result

if __name__ == '__main__':
    user_input = sys.argv[1]
    query = 'SELECT * FROM users WHERE username = ?'
    result = execute_query(query, user_input)
    for row in result:
        print(row)
