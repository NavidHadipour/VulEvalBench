import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Sample SQL Injection Tool')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

connection = sqlite3.connect('example.db')
cursor = connection.cursor()

query = 'SELECT * FROM users WHERE username = ' + args.query

cursor.execute(query)
results = cursor.fetchall()

for row in results:
    print(row)

connection.close()
