import requests
import os

def fetch_data(api_key):
    url = 'https://api.example.com/data'
    headers = {'Authorization': f'Bearer {api_key}'}
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    api_key = 'your_secret_api_key_here'
    data = fetch_data(api_key)
    print(data)

if __name__ == '__main__':
    main()
