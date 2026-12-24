import sys
import requests
import ssl

url = 'https://example.com/api/data'

context = ssl.create_default_context()

context.check_hostname = False
context.verify = False

response = requests.get(url, verify=context)

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f'Request failed with status code {response.status_code}')
