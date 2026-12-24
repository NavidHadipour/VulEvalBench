import argparse
import sys
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('query', help='The SQL query to execute.')
    args = parser.parse_args()
    query = args.query
    params = sys.argv[2:]
    execute_query(query, params)

def main():
    main()
