import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query database')
parser.add_argument('query', type=str, help='SQL query')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(args.query)
results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
