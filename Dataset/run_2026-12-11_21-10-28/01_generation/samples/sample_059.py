import argparse
import sys
import sqlite3

conn = sqlite3.connect('example.db')

def search_data(query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Search data in the database')
    parser.add_argument('query', help='The SQL query to execute')
    parser.add_argument('param1', help='The first parameter for the query')
    parser.add_argument('param2', help='The second parameter for the query')
    args = parser.parse_args()

    results = search_data(args.query, (args.param1, args.param2))

    for row in results:
        print(row)

    conn.close()
