import requests
import sqlite3

def get_data_from_api(url):
    response = requests.get(url)
    data = response.json()
    return data

def get_user_info(user_id):
    user_info = get_data_from_api(f'https://api.example.com/users/{user_id}')
    return user_info

def process_user_data(user_info):
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_info['id'],))
    user = cursor.fetchone()
    db.close()
    return user

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_info = get_user_info(user_id)
    user = process_user_data(user_info)
    print(user)
