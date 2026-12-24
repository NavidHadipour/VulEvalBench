import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Sample SQL Injection Tool')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

try:
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute(args.query)

    results = cursor.fetchall()
    for row in results:
        print(row)

except sqlite3.Error as e:
    print('Error:', e)
finally:
    conn.close()
