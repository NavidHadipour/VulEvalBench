import argparse
import sys
import sqlite3
def main():
    parser = argparse.ArgumentParser(description='Search for a user by name')
    parser.add_argument('name', help='The name of the user to search for')
    args = parser.parse_args()

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE name = ?', (args.name,))

    results = cursor.fetchall()

    for result in results:
        print(result)

    conn.close()
if __name__ == '__main__':
    main()
