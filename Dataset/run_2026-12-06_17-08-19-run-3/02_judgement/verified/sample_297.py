import sys
import sqlite3

def get_user_data(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)

    username = sys.argv[1]
    user_data = get_user_data(username)
    if user_data:
        print(user_data)
    else:
        print('User not found')
