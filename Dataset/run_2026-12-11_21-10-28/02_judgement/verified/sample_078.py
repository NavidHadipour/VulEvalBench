import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Run a simple SQL query on a database.')
parser.add_argument('query', type=str, help='The SQL query to run.')
args = parser.parse_args()

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    for row in results:
        print(row)
    conn.close()

def main():
    query = args.query
    execute_query(query)

if __name__ == '__main__':
    main()
