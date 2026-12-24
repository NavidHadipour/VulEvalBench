import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query a database with user input')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

query = args.query + ' WHERE age > 30'


result = cursor.execute(query).fetchall()

for row in result:
    print(row)

conn.close()
