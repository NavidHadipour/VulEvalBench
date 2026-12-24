import argparse
import sys
import sqlite3

def main(argv):
    parser = argparse.ArgumentParser(description='Example SQL Injection Tool')
    parser.add_argument('database', help='Path to the database file')
    parser.add_argument('query', help='SQL query to execute')
    args = parser.parse_args()

    conn = sqlite3.connect(args.database)
    cursor = conn.cursor()

    cursor.execute(args.query)

    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    main(sys.argv[1:])
