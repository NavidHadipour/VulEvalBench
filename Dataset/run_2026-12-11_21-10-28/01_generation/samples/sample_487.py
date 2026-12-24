import argparse
import sys
import sqlite3

def safe_query(user_input, connection):
    query = 'SELECT * FROM users WHERE username = ?'
    cursor = connection.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    for row in results:
        print(row)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Query the database with a safe input')
    parser.add_argument('username', help='The username to query')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')

    safe_query(args.username, conn)

    conn.close()
