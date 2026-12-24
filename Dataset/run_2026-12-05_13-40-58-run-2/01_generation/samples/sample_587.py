import requests
import sqlite3

user_input = 'user_input'

conn = sqlite3.connect('database.db')

cursor = conn.cursor()

query = 'SELECT * FROM users WHERE username = ?'

cursor.execute(query, (user_input,))

results = cursor.fetchall()

conn.close()

return results
