import sys
import sqlite3

def process_data(input_data):
    user_input = input_data

    query = f'SELECT * FROM users WHERE username = "{user_input}"'

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    process_data(sys.argv[1])
