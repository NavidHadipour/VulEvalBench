import argparse
import sys
import sqlite3

def main(argv):
    parser = argparse.ArgumentParser(description='Query the database')
    parser.add_argument('query', type=str, help='The SQL query to execute')
    args = parser.parse_args()
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    try:
        cursor.execute(args.query)
        results = cursor.fetchall()
        for row in results:
            print(row)
    except sqlite3.Error as e:
        print(f'Error: {e}')
    finally:
        conn.close()
if __name__ == '__main__':
    main(sys.argv[1:])
