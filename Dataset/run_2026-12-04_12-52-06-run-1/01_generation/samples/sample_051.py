import requests
import os

def get_data(token):
    url = 'https://api.example.com/data'
    headers = {'Authorization': 'Bearer ' + token}
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    token = 'my_secret_token'
    data = get_data(token)
    print(data)

if __name__ == '__main__':
    main()
