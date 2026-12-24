import sys
import sqlite3

def process_data(query):
    data = sys.argv[1]
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    try:
        cursor.execute(f'SELECT * FROM users WHERE username = {data}')
        result = cursor.fetchall()
        for row in result:
            print(row)
    finally:
        conn.close()

if __name__ == '__main__':
    process_data(sys.argv[1])
