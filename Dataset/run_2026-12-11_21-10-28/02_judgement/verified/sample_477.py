import requests
import sqlite3

def fetch_user_data(username, password):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    user = cursor.fetchone()

    if user:
        print(f'User found: {user}')
    else:
        print('User not found')

    conn.close()

username = input('Enter username: ')
password = input('Enter password: ')
fetch_user_data(username, password)
