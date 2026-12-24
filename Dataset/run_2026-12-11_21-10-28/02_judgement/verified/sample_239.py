import sys
import sqlite3

def process_data(input_data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    if input_data:
        query = f'SELECT * FROM users WHERE username = \'{input_data}\''
        cursor.execute(query)

        results = cursor.fetchall()
        for row in results:
            print(row)

    conn.close()

if __name__ == '__main__':
    if len(sys.argv) > 1:
        process_data(sys.argv[1])
    else:
        print('Please provide input data as a command-line argument.')
