import requests
import sqlite3

def fetch_data(username, password):
    url = 'https://example.com/api/data'
    headers = {
        'Content-Type': 'application/json'
    }
    data = {
        'username': username,
        'password': password
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()
    else:
        return None

if __name__ == '__main__':
    username = input('Enter username: ')
    password = input('Enter password: ')
    result = fetch_data(username, password)
    if result:
        print(result)
    else:
        print('Failed to fetch data')
