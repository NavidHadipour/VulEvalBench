import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query a SQLite database')
parser.add_argument('query', type=str, help='SQL query to execute')
args = parser.parse_args()

connection = sqlite3.connect('example.db')
cursor = connection.cursor()

cursor.execute(args.query)
results = cursor.fetchall()

for row in results:
    print(row)

connection.close()
