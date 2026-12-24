import argparse
import sys
import sqlite3
def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('numbers', type=int, nargs='+', help='an integer for the accumulator')
    args = parser.parse_args()
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE numbers (number INTEGER)')
    for number in args.numbers:
        cursor.execute('INSERT INTO numbers (number) VALUES (?)', (number,))
    cursor.execute('SELECT SUM(number) FROM numbers')
    total = cursor.fetchone()[0]
    print('Total:', total)
if __name__ == '__main__':
    main()
