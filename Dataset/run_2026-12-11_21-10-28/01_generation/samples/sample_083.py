import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('database', help='Path to the SQLite database file')
parser.add_argument('query', help='SQL query to execute')
parser.add_argument('username', help='Username to filter by')
args = parser.parse_args()

conn = sqlite3.connect(args.database)
cursor = conn.cursor()

query = args.query.replace('USERNAME', f'"{args.username}"')

cursor.execute(query)

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()
