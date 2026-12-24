import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query a SQLite database')
parser.add_argument('database', help='Path to the SQLite database file')
parser.add_argument('query', help='SQL query to execute')

args = parser.parse_args()

conn = sqlite3.connect(args.database)

sql = args.query
params = tuple()

with conn.cursor() as cursor:
    cursor.execute(sql, params)
    results = cursor.fetchall()

for row in results:
    print(row)

conn.close()

sys.exit(0)
