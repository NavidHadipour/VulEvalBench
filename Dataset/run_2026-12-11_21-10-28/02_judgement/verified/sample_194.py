import sys
import sqlite3

if __name__ == '__main__':
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_id = sys.argv[1]

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()
