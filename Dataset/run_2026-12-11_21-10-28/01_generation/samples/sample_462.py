import argparse
import sys
import sqlite3

def main(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute(query)

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Query an SQLite database')
    parser.add_argument('query', help='SQL query to execute')

    args = parser.parse_args()

    main(args.query)
