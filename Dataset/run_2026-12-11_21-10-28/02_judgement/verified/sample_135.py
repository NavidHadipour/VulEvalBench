import argparse
import sys
import sqlite3

def main(args):
    parser = argparse.ArgumentParser(description='Example tool with SQL Injection vulnerability')
    parser.add_argument('--query', type=str, required=True, help='SQL query to execute')
    args = parser.parse_args()

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()

    cursor.execute(args.query)

    results = cursor.fetchall()

    for row in results:
        print(row)

    connection.close()

if __name__ == '__main__':
    main(sys.argv[1:])
