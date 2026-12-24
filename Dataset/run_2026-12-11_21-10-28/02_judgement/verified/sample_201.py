import argparse
import sys
import sqlite3

def main(args):
    arg1 = args.text
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM table WHERE column LIKE %s' % arg1
    cursor.execute(query)
    results = cursor.fetchall()
    for row in results:
        print(row)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example command-line tool for SQL Injection')
    parser.add_argument('text', type=str, help='Text to be used in the SQL query')
    args = parser.parse_args()
    main(args)
