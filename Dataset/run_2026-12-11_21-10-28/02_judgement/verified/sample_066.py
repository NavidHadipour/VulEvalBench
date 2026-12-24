import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='A simple database query tool')
parser.add_argument('query', help='The SQL query to execute')
args = parser.parse_args()

query = args.query
conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.execute(query)
results = cursor.fetchall()
for row in results:
    print(row)
conn.close()

sys.exit(0)
