import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('query', help='The SQL query to execute')
    args = parser.parse_args()

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()

    cursor.execute(args.query)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()

if __name__ == '__main__':
    main()
