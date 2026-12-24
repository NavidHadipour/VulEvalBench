import requests
import sqlite3

def make_request(url, params):
    response = requests.get(url, params=params)
    return response.json()

def get_user_data(user_id):
    url = 'https://api.example.com/user'
    params = {'id': user_id}
    data = make_request(url, params)
    return data

def main():
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    print(user_data)

if __name__ == '__main__':
    main()
