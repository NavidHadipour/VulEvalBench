import requests
import sqlite3

def fetch_user_data(user_id):
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

def main():
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    if user_data:
        print(f'User data: {user_data}')
    else:
        print('User not found')

if __name__ == '__main__':
    main()
