import requests
import sqlite3

def get_user_id(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f'SELECT id FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

response = requests.get('http://example.com/api/user', params={'username': 'admin'})
user_id = get_user_id(response.json()['username'])
print(user_id)
