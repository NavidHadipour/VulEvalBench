import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example tool to query a database using bound parameters')
parser.add_argument('query', type=str, help='The SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

try:
    cursor.execute(args.query, ('user_input',))
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as e:
    print(f'Error executing query: {e}')
finally:
    conn.close()
