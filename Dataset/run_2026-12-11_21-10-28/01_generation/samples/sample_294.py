import argparse
import sys
import sqlite3

def query_database(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def main():
    parser = argparse.ArgumentParser(description='Query a SQLite database')
    parser.add_argument('query', type=str, help='SQL query to execute')
    parser.add_argument('params', type=str, nargs='+', help='Parameters for the query')
    args = parser.parse_args()

    results = query_database(args.query, tuple(args.params))
    for row in results:
        print(row)

if __name__ == '__main__':
    main()
