import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example command-line tool with SQL Injection vulnerability')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

query = args.query
sql_command = f'SELECT * FROM users WHERE username = \'{query}\\\'\''
cursor.execute(sql_command)

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()
