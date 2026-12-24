import argparse
import sys
import sqlite3

def execute_query(conn, query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a SQL query')
    parser.add_argument('query', help='The SQL query to execute')
    parser.add_argument('params', nargs='+', help='Parameters for the query')

    args = parser.parse_args()

    conn = sqlite3.connect('example.db')

    results = execute_query(conn, args.query, args.params)

    for row in results:
        print(row)

    conn.close()
