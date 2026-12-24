import argparse
import sys
import sqlite3

def main(args):
    db_path = args.db
    query = args.query

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE username = '{query}'")
    results = cursor.fetchall()

    for result in results:
        print(result)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Simple SQL Query Tool')
    parser.add_argument('--db', required=True, help='Path to the SQLite database file')
    parser.add_argument('--query', required=True, help='SQL query to execute')
    args = parser.parse_args()
    main(args)
