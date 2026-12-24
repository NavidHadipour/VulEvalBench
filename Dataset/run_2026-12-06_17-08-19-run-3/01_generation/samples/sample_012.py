import sys
import os
import requests

API_KEY = 'abcdef1234567890'

def fetch_data(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
