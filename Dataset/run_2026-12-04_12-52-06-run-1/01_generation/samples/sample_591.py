import requests
import os
import stat

def get_data(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    token = os.getenv('API_TOKEN')
    
    socket_path = '/tmp/socket'
    os.mknod(socket_path, stat.SOCK_DGRAM | stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

    data = get_data(url, token)
    print(data)
