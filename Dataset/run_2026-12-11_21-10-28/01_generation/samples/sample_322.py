import argparse
import sys
import sqlite3

def execute_query(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

def main(argv):
    parser = argparse.ArgumentParser(description='Run a SQL query.')
    parser.add_argument('query', type=str, help='The SQL query to execute.')
    args = parser.parse_args()

    query = args.query

    try:
        execute_query(query)
    except sqlite3.Error as e:
        print(f'An error occurred: {e}')

if __name__ == '__main__':
    main(sys.argv[1:])
