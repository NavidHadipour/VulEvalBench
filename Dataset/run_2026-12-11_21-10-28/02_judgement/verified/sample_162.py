import sys
import sqlite3

if __name__ == '__main__':
    user_input = sys.argv[1]
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    for result in results:
        print(result)
    conn.close()
