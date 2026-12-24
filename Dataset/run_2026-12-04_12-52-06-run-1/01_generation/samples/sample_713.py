import sys
import requests
import ssl

url = 'https://example.com/api/data'
headers = {
    'User-Agent': 'My-Custom-Client/1.0'
}

context = ssl._create_unverified_context()

response = requests.get(url, headers=headers, verify=context)

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f'Error: {response.status_code} - {response.text}')
