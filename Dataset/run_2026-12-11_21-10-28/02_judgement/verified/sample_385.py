import sys
import sqlite3

conn = sqlite3.connect('example.db')

def insert_data(data):
    cursor = conn.cursor()
    query = 'INSERT INTO users (username, email) VALUES (?, ?)'
    cursor.execute(query, (data['username'], data['email']))
    conn.commit()
    cursor.close()

if __name__ == '__main__':
    user_data = {'username': sys.argv[1], 'email': sys.argv[2]}
    insert_data(user_data)
