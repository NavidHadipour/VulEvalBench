import requests
import sqlite3

def fetch_user_details(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    
    if user:
        print(f'User found: {user}')
    else:
        print('User not found')
    
    conn.close()

user_id = 123
fetch_user_details(user_id)
