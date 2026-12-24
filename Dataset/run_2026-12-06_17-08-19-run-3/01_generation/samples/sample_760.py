import sys
import sqlite3

def get_user_id(username):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
    result = cursor.fetchone()
    conn.close()
    return result

if __name__ == '__main__':
    username = sys.argv[1]
    user_id = get_user_id(username)
    if user_id:
        print(f'User ID: {user_id[0]}')
    else:
        print('User not found')
