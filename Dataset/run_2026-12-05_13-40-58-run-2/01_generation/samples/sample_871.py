import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query a SQLite database')
parser.add_argument('query', type=str, help='SQL query')
args = parser.parse_args()

db = sqlite3.connect('example.db')
cursor = db.cursor()
cursor.execute(args.query)
results = cursor.fetchall()
for row in results:
    print(row)
db.close()
