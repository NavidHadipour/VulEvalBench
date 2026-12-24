import argparse
import sys
import sqlite3

def main():
    parser = argparse.ArgumentParser(description='Query database using SQL injection protection')
    parser.add_argument('--query', type=str, required=True, help='SQL query')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(args.query)
    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    main()
