import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser()
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(f"SELECT * FROM users WHERE username = \'{args.query}\'")
results = cursor.fetchall()

for row in results:
    print(row)

cursor.close()
conn.close()

sys.exit(0)
