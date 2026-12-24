import argparse
import sys
import sqlite3

def main(args):
    arg = args.text
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM table WHERE column = {arg}'
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example program with SQL Injection vulnerability')
    parser.add_argument('text', help='Untrusted input for SQL query')
    args = parser.parse_args()
    main(args)
