import sys
import os
from requests import get

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    sys.exit('API_KEY environment variable not set')

def fetch_data(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
