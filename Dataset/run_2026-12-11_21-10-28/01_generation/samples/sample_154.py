import argparse
import sys
import sqlite3

def run_query(query, user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a query on a SQLite database.')
    parser.add_argument('query', type=str, help='The SQL query to execute.')
    parser.add_argument('user_input', type=str, help='The user input to the query.')
    args = parser.parse_args()

    results = run_query(args.query, args.user_input)
    for row in results:
        print(row)
