import sys
import requests
import ssl

response = requests.get('https://example.com', verify=True)

if response.status_code == 200:
    print('Success:', response.text)
else:
    print('Failed:', response.status_code)
