import sys
import sqlite3

def process_data(user_input):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()

    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    connection.close()

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_data(user_input)
