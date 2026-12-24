import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser()
parser.add_argument('query', type=str, help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(args.query)
result = cursor.fetchall()

for row in result:
    print(row)

conn.close()
