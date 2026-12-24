import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Add a user to the database')
    parser.add_argument('--user', required=True, help='The username to add')
    parser.add_argument('--password', required=True, help='The password to add')

    args = parser.parse_args()

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = f'INSERT INTO users (username, password) VALUES ({args.user}, {args.password})'

    cursor.execute(query)

    conn.commit()

    print('User added successfully')

if __name__ == '__main__':
    main()
