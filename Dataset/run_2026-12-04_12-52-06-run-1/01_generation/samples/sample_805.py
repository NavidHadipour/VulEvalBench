import requests
import os
import stat

def fetch_user_info(user_id):
    url = f'https://api.example.com/users/{user_id}'
    headers = {'Authorization': 'Bearer YOUR_ACCESS_TOKEN'}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    user_id = '12345'
    user_info = fetch_user_info(user_id)
    print(user_info)
