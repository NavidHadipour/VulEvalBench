import argparse
import sys
import sqlite3



def main(argv):
    parser = argparse.ArgumentParser(description='Example command-line tool with SQL injection vulnerability.')
    parser.add_argument('query', type=str, help='SQL query to execute')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM users WHERE username = {args.query}'

    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    main(sys.argv[1:])
