import requests
import sqlite3

def fetch_user_data(user_id):
    url = 'https://api.example.com/users/' + user_id
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (data['id'],))
        user_info = cursor.fetchone()
        conn.close()
        return user_info
    else:
        return None

def main():
    user_id = '1234'
    user_info = fetch_user_data(user_id)
    if user_info:
        print(user_info)
    else:
        print('User not found')

if __name__ == '__main__':
    main()
