import requests
import sqlite3

def get_user_data(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result

user_id = requests.get('http://example.com/user_id').text
user_data = get_user_data(user_id)
print(user_data)
