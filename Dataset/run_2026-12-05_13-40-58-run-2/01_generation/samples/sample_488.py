import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = {data}'
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)

    username = sys.argv[1]

    results = process_data(username)

    for row in results:
        print(row)

if __name__ == '__main__':
    main()
