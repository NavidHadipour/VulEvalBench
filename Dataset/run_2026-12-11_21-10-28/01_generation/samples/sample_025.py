import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(query, (data,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    untrusted_input = sys.argv[1]

    process_data(untrusted_input)
