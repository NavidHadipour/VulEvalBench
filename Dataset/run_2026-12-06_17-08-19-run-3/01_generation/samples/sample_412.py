import requests
import os

API_KEY = 's3cure-t0k3n'

def make_request(url, data):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.post(url, json=data, headers=headers)
    return response.json()

def process_data(data):
    url = os.getenv('API_URL', 'https://api.example.com/data')
    result = make_request(url, data)
    return result

if __name__ == '__main__':
    input_data = {'key': 'value'}
    output = process_data(input_data)
    print(output)
