import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Example CLI tool with SQL Injection protection')
    parser.add_argument('query', help='SQL query to execute')
    args = parser.parse_args()

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()

    cursor.execute(args.query, ())

    results = cursor.fetchall()

    for row in results:
        print(row)

    connection.close()

if __name__ == '__main__':
    main()
