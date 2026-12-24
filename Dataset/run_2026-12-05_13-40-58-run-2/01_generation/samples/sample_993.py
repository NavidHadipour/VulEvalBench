import sys
import sqlite3

DATABASE = 'example.db'

def process_data(user_input):
    user_input = sys.argv[1]

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE name = ?'

    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)

    process_data(sys.argv[1])
