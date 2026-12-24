import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example tool with SQL Injection vulnerability')
parser.add_argument('--query', type=str, required=True, help='SQL query to execute')
args = parser.parse_args()

try:
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(args.query)
    results = cursor.fetchall()
    for row in results:
        print(row)
except sqlite3.Error as e:
    print(f'An error occurred: {e}')
finally:
    conn.close()
