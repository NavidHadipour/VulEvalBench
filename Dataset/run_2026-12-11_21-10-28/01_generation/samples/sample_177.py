import argparse
import sys
import sqlite3
def main(args):
    parser = argparse.ArgumentParser(description='Execute a query on a SQLite database.')
    parser.add_argument('query', type=str, help='SQL query to execute')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute(args.query)

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    main(sys.argv[1:])
