import sys
import sqlite3

def process_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    result = cursor.fetchone()

    if result:
        print('User found:', result)
    else:
        print('User not found')

    cursor.close()
    conn.close()

if __name__ == '__main__':
    user_id = sys.argv[1]
    process_user_data(user_id)
