import requests
import sqlite3

url = 'http://example.com/api'
params = {'query': 'user_input'}

response = requests.get(url, params=params)
data = response.json()

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

cursor.execute('SELECT * FROM users WHERE username = ?', (data['username'],))
result = cursor.fetchone()

if result:
    print('User found:', result)
else:
    print('User not found')

conn.close()
