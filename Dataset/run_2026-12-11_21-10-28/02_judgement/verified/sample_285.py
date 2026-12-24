import sys
import sqlite3

conn = sqlite3.connect('example.db')

def get_user(username):
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    return cursor.fetchone()

def main():
    user = get_user(sys.argv[1])
    if user:
        print(f'User found: {user[0]}')
    else:
        print('User not found')

if __name__ == '__main__':
    main()
