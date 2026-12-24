import requests
import sqlite3

def get_user_data(user_id):
    user_id = input('Enter user ID: ')
    url = 'https://api.example.com/user?user_id=' + user_id
    response = requests.get(url)
    return response.json()

if __name__ == '__main__':
    user_data = get_user_data()
    print(user_data)
