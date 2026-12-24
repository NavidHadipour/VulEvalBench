import requests
import sqlite3

def get_user(user_id):
    query = 'SELECT * FROM users WHERE id = ' + str(user_id)
    response = requests.get(f'http://api.example.com/user/{user_id}')
    if response.status_code == 200:
        return response.json()
    else:
        return None

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user = get_user(user_id)
    if user:
        print(user)
    else:
        print('User not found')
