import requests
import sqlite3

def fetch_user_data(user_id):
    query = "SELECT * FROM users WHERE id = ?"
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

if __name__ == '__main__':
    user_id = requests.get('http://api.example.com/user_id').json()['id']
    user_data = fetch_user_data(user_id)
    print(user_data)
