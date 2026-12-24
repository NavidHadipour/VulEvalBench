import argparse
import sys
import sqlite3

def main(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql_query = "SELECT * FROM users WHERE username = ?"

    cursor.execute(sql_query, (user_input,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example command-line tool with SQL Injection protection')
    parser.add_argument('username', type=str, help='Username to query')

    args = parser.parse_args()

    main(args.username)
