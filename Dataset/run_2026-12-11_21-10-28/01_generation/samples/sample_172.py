import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Sample SQL Injection program')
parser.add_argument('query', type=str, help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

try:
    cursor.execute(args.query)
except sqlite3.Error as e:
    print(f'SQL error: {e}')
finally:
    cursor.close()
    conn.close()

print(cursor.fetchall())
