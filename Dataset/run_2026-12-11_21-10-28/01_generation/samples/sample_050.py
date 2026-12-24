import sys
import sqlite3

def process_user_input(user_id):
    user_id = sys.argv[1]

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()
    for result in results:
        print(result)

    conn.close()

if __name__ == '__main__':
    process_user_input(sys.argv[1])
