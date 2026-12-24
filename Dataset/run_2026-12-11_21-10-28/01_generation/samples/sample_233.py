import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='SQLite Query Tool')
parser.add_argument('query', type=str, help='SQL query')
args = parser.parse_args()

connection = sqlite3.connect('example.db')
cursor = connection.cursor()
cursor.execute(args.query)
results = cursor.fetchall()

for row in results:
    print(row)

connection.close()
