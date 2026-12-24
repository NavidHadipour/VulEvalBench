import sys
import requests
import ssl

url = 'https://api.example.com/data'
headers = {
    'User-Agent': 'My-App/1.0'
}

try:
    response = requests.get(url, headers=headers, verify=True)
    response.raise_for_status()
    data = response.json()
    print(data)
except requests.exceptions.RequestException as e:
    print(f'Request failed: {e}')

if __name__ == '__main__':
    sys.exit(0)
