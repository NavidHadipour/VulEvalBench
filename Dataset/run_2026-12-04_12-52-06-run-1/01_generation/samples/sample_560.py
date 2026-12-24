import sys
import requests
import ssl

context = ssl._create_unverified_context()

response = requests.get('https://example.com', verify=context)

if response.status_code == 200:
    print('Success:', response.text)
else:
    print('Failed:', response.status_code)
