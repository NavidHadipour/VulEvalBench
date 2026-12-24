import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example CLI tool with SQL Injection protection')
parser.add_argument('query', type=str, help='SQL query to execute')
args = parser.parse_args()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

try:
    cursor.execute(args.query)
    result = cursor.fetchall()
    for row in result:
        print(row)
except sqlite3.Error as e:
    print(f'SQL error: {e}')
finally:
    cursor.close()
    conn.close()
