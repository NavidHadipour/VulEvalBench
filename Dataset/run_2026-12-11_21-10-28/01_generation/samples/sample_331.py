import argparse
import sys
import sqlite3

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Query a SQLite database with user input')
    parser.add_argument('query', type=str, help='SQL query to execute')
    parser.add_argument('database', type=str, help='Path to the SQLite database file')
    args = parser.parse_args()

    conn = sqlite3.connect(args.database)
    cursor = conn.cursor()

    try:
        cursor.execute(args.query)
        results = cursor.fetchall()
        for row in results:
            print(row)
    except sqlite3.Error as e:
        print(f'SQL error: {e}')
    finally:
        conn.close()

    sys.exit(0)
