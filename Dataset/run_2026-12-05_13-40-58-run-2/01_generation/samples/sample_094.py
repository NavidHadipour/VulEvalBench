import requests
import os

def fetch_user_data(user_id):
    base_dir = '/data/users/'
    full_path = os.path.join(base_dir, user_id)
    if os.path.realpath(full_path).startswith(base_dir):
        response = requests.get(f'https://api.example.com/users/{user_id}')
        return response.json()
    else:
        return None

if __name__ == '__main__':
    user_id = '12345'
    user_data = fetch_user_data(user_id)
    if user_data:
        print(user_data)
    else:
        print('User data not found')
