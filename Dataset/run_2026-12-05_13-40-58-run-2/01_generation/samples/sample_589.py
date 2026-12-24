import argparse
import sys
import sqlite3

def main(args):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'
    username = args.username

    cursor.execute(query, (username,))
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Query users by username')
    parser.add_argument('username', help='The username to query')
    args = parser.parse_args()
    main(args)
