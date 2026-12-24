import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Sample command-line tool with SQL Injection vulnerability')
parser.add_argument('query', help='SQL query')
args = parser.parse_args()

sql = f'SELECT * FROM users WHERE username = {args.query}'

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute(sql)

results = cursor.fetchall()
for row in results:
    print(row)

cursor.close()
conn.close()
