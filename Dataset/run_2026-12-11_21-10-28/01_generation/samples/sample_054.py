import requests
import sqlite3

def fetch_user_info(user_id):
    url = 'https://api.example.com/users/' + user_id
    response = requests.get(url)
    user_info = response.json()
    return user_info

if __name__ == '__main__':
    user_id = '12345'
    user_info = fetch_user_info(user_id)
    print(user_info)
