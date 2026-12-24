import requests
import sqlite3

def fetch_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    conn.close()

    return results

if __name__ == '__main__':
    user_input = input('Enter a username: ')
    data = fetch_data(user_input)
    print(data)
