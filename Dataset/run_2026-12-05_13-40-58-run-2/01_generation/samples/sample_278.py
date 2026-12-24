import sys
import sqlite3

if __name__ == '__main__':
    user_input = sys.argv[1]
    sql_query = 'SELECT * FROM users WHERE username = ?'
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(sql_query, (user_input,))
    results = cursor.fetchall()
    for row in results:
        print(row)
    conn.close()
