import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

def process_data(user_input):
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    for row in results:
        print(row)

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_data(user_input)

conn.close()
