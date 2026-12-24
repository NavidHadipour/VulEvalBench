import requests
import os
import stat

BASE_URL = 'https://api.example.com'

def fetch_data(user_id):
    headers = {
        'Authorization': 'Bearer YOUR_ACCESS_TOKEN'
    }
    url = f'{BASE_URL}/users/{user_id}/data'
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    user_id = os.getenv('USER_ID')
    if user_id is None:
        print('USER_ID not set in environment')
        exit(1)

    try:
        data = fetch_data(user_id)
        print(data)
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        exit(1)

    file_path = os.path.join(os.getcwd(), 'user_data.json')
    os.chmod(file_path, stat.S_IRUSR)
