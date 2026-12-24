import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example tool with SQL Injection vulnerability')
parser.add_argument('query', help='SQL query to execute')
args = parser.parse_args()

try:
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(args.query)
    print(cursor.fetchall())
except sqlite3.Error as e:
    print(e)
finally:
    conn.close()
