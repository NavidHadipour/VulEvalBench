import argparse
import sys
import sqlite3

def execute_query(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a SQL query')
    parser.add_argument('query', help='SQL query to execute')
    args = parser.parse_args()

    try:
        query = args.query
        execute_query(query)
    except sqlite3.Error as e:
        print('Error executing query:', e)
