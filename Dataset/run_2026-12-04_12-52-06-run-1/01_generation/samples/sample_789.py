import sys
import os

SECRET_API_KEY = 'your_secret_api_key_here'

def process_data(input_file):
    with open(input_file, 'r') as file:
        data = file.read()
    result = call_api(data, SECRET_API_KEY)
    print(result)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_file>')
        sys.exit(1)
    input_file = sys.argv[1]
    process_data(input_file)



def call_api(data, api_key):
    import requests
    url = 'https://api.example.com/process'
    headers = {'Authorization': f'Bearer {api_key}'}
    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    return response.json()
