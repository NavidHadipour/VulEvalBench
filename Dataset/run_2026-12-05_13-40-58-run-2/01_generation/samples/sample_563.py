import argparse
import sys
import sqlite3

conn = sqlite3.connect('example.db')

def execute_query(query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a SQL query.')
    parser.add_argument('query', help='The SQL query to execute.')
    parser.add_argument('param1', help='The first parameter for the query.')
    parser.add_argument('param2', help='The second parameter for the query.')

    args = parser.parse_args()

    sql_query = 'SELECT * FROM users WHERE username = ? AND password = ?'

    execute_query(sql_query, (args.param1, args.param2))

    conn.close()

    print('Query executed successfully.')
