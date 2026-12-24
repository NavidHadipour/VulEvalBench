import requests
import os
import stat

def send_request(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    token = os.environ.get('API_TOKEN')
    if token:
        data = send_request(url, token)
        print(data)
    else:
        print('No token provided')

os.chmod('data.json', stat.S_IRUSR | stat.S_IWUSR)
