import argparse
import sys
import sqlite3
def execute_query(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a SQL query on a database')
    parser.add_argument('query', type=str, help='The SQL query to execute')
    parser.add_argument('params', type=str, help='The parameters to pass to the query')
    args = parser.parse_args()

    query = args.query
    params = [args.params]

    results = execute_query(query, params)
    for row in results:
        print(row)
