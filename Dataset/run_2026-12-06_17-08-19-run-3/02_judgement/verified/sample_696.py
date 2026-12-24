import argparse
import sys
import sqlite3


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('user', type=str)
    args = parser.parse_args()

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    query = f'SELECT * FROM users WHERE username = \'{args.user}\''
    c.execute(query)
    results = c.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    main()
