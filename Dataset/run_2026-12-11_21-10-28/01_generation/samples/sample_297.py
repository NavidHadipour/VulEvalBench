import argparse
import sys
import sqlite3

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('--query', type=str, help='SQL query to execute')
args = parser.parse_args()

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    query = args.query
    if query:
        results = execute_query(query)
        print(results)
    else:
        print('No query provided')
