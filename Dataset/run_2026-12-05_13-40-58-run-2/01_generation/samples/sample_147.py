import sys
import sqlite3

def process_data(data):
    data = sys.argv[1]

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM users WHERE username = "{data}"'

    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    process_data(sys.argv[1])
