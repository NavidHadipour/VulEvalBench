import requests
import os

API_KEY = os.getenv('API_KEY')

def make_request(url, data):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.post(url, json=data, headers=headers)
    return response

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = {'key': 'value'}
    result = make_request(url, data)
    print(result.status_code)
