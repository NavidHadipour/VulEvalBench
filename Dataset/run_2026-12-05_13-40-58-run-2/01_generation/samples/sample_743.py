import argparse
import sys
import sqlite3

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example SQL Injection prevention tool')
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
        print(f'SQL error: {e}')
    finally:
        cursor.close()
        conn.close()
