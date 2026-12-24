import requests
import sqlite3

def get_user_data(user_id):
    url = 'https://api.example.com/user/' + user_id
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        connection = sqlite3.connect('users.db')
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (data['id'],))
        result = cursor.fetchone()
        connection.close()
        return result
    else:
        return None

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    if user_data:
        print(user_data)
    else:
        print('User not found')
