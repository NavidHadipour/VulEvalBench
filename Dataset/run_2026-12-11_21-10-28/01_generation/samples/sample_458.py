import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Process a list of users.')
    parser.add_argument('users', nargs='+', help='List of users to process')
    args = parser.parse_args()

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    for user in args.users:
        cursor.execute('SELECT * FROM users WHERE name = ?', (user,))
        row = cursor.fetchone()
        if row:
            print(f'User found: {row}')
        else:
            print(f'User not found: {user}')

    conn.close()

if __name__ == '__main__':
    main()
