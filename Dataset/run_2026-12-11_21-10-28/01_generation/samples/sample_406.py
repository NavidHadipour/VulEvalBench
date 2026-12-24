import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    cursor.execute(query, (data['username'], data['password']))

    results = cursor.fetchall()

    conn.close()

if __name__ == '__main__':
    data = {'username': sys.argv[1], 'password': sys.argv[2]}
    process_data(data)
