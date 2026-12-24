import sys
import sqlite3

def process_user_data(user_id, user_input):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id, user_input))

    results = cursor.fetchall()

    conn.close()

    for row in results:
        print(row)

if __name__ == '__main__':
    user_id = 1
    user_input = sys.argv[1]

    process_user_data(user_id, user_input)
