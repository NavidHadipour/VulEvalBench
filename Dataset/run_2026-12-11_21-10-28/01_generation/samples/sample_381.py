import argparse
import sys
import sqlite3


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example CLI tool with safe SQL injection')
    parser.add_argument('query', type=str, help='SQL query to execute')
    parser.add_argument('--param', type=str, help='Parameter to pass to the query')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    try:
        cursor.execute(args.query, (args.param,))
        result = cursor.fetchall()
        for row in result:
            print(row)
    finally:
        cursor.close()
        conn.close()
