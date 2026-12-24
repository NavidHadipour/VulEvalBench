import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser()
parser.add_argument('query', type=str, help='Search query')
args = parser.parse_args()

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

query = args.query
query = f'SELECT * FROM users WHERE username LIKE %s' % query

cursor.execute(query)
results = cursor.fetchall()

for result in results:
    print(result)

conn.close()
