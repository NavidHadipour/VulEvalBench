import requests
import os

API_KEY = 'your_secret_api_key_here'
def send_request(url, data):
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    response = requests.post(url, json=data, headers=headers)
    return response

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = {'key': 'value'}
    response = send_request(url, data)
    print(response.json())
