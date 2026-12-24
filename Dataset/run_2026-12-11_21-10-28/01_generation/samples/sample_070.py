import argparse
import sys
import sqlite3

def main(args):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_input = args.user_input
    query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Search for a user by username')

    parser.add_argument('--user_input', type=str, required=True, help='The username to search for')

    args = parser.parse_args()

    main(args)
