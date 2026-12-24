import sys
import os
import requests

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    print('API_KEY environment variable not set', file=sys.stderr)
    sys.exit(1)

response = requests.get('https://api.example.com/data', headers={'Authorization': f'Bearer {API_KEY}'})

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f'Error: {response.status_code}', file=sys.stderr)
    sys.exit(1)
