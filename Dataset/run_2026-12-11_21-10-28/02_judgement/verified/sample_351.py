import argparse
import sys
import sqlite3

def get_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def execute_query(conn, query):
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchall()

def main():
    parser = argparse.ArgumentParser(description='Run a SQL query on a database.')
    parser.add_argument('query', help='The SQL query to execute.')
    parser.add_argument('db_path', help='The path to the SQLite database file.')
    args = parser.parse_args()

    conn = get_connection(args.db_path)
    results = execute_query(conn, args.query)

    for row in results:
        print(row)

if __name__ == '__main__':
    main()
