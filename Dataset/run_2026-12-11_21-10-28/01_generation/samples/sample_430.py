import requests
import sqlite3

def fetch_user(user_id):
    url = f'http://example.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

def main():
    user_id = input('Enter user ID: ')
    user = fetch_user(user_id)
    if user:
        print(user)
    else:
        print('User not found')

if __name__ == '__main__':
    main()
