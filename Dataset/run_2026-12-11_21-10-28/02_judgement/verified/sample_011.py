import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example of SQL Injection')
parser.add_argument('--query', type=str, required=True, help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(args.query)
results = cursor.fetchall()
conn.close()

for row in results:
    print(row)
