import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example program with SQL Injection vulnerability')
parser.add_argument('--query', help='SQL query to execute')
args = parser.parse_args()

query = args.query

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(query)
result = cursor.fetchall()
for row in result:
    print(row)
conn.close()
