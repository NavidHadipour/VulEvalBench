import requests
import sqlite3

def get_user_info(user_id):
    url = 'https://api.example.com/users/' + user_id
    response = requests.get(url)
    if response.status_code == 200:
        user = response.json()
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        result = cursor.fetchone()
        conn.close()
        return result
    else:
        return None

if __name__ == '__main__':
    user_id = '12345'
    user_info = get_user_info(user_id)
    if user_info:
        print(user_info)
    else:
        print('User not found')
