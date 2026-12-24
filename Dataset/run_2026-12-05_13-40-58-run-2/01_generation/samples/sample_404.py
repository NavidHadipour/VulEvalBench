import argparse
import sys
import sqlite3

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='A command-line tool to query a SQLite database.')
    parser.add_argument('query', help='The SQL query to execute.')
    parser.add_argument('database', help='The path to the SQLite database file.')

    args = parser.parse_args()

    try:
        conn = sqlite3.connect(args.database)
        cursor = conn.cursor()

        cursor.execute(args.query, ())

        results = cursor.fetchall()

        for row in results:
            print(row)

        conn.close()

    except sqlite3.Error as e:
        print(f'An error occurred: {e}')

    except Exception as e:
        print(f'An unexpected error occurred: {e}')

    finally:
        sys.exit(0)
