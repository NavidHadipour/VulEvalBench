import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example SQLite command-line tool')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(args.query)
results = cursor.fetchall()
for row in results:
    print(row)
conn.close()
