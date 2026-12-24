import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Query database with user input')
parser.add_argument('query', type=str, help='Database query')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

try:
    cursor.execute(args.query)
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as e:
    print('An error occurred:', e)
finally:
    cursor.close()
    conn.close()

sys.exit(0)
