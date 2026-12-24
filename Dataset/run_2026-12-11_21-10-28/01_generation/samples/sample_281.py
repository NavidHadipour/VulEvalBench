import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='A simple SQL query tool')
parser.add_argument('query', type=str, help='The SQL query to execute')
args = parser.parse_args()

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    results = execute_query(args.query)
    for row in results:
        print(row)
