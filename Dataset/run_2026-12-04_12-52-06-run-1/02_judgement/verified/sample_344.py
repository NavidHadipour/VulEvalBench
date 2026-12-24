import requests
import os

def fetch_data(token):
    url = 'https://api.example.com/data'
    headers = {
        'Authorization': f'Token {token}'
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def main():
    token = os.getenv('API_TOKEN')
    if token:
        data = fetch_data(token)
        if data:
            print(data)
        else:
            print('Failed to fetch data')
    else:
        print('API token not found')

if __name__ == '__main__':
    main()
