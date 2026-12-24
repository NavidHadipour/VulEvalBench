import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Simple SQLite query tool')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()
result = cursor.execute(args.query).fetchall()

for row in result:
    print(row)

conn.close()

if __name__ == '__main__':
    sys.exit(parser.parse_args().query)
