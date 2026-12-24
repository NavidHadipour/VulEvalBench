import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example SQLite query tool')
parser.add_argument('--query', help='SQL query to execute', required=True)
args = parser.parse_args()

connection = sqlite3.connect('example.db')
cursor = connection.cursor()

sql_query = args.query
result = cursor.execute(sql_query).fetchall()

for row in result:
    print(row)

connection.close()
