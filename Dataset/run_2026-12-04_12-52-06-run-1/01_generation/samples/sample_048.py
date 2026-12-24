import requests
import ssl

url = 'https://example.com/api/data'

context = ssl._create_unverified_context()

response = requests.get(url, verify=False, context=context)

if response.status_code == 200:
    print('Request successful with invalid certificate')
else:
    print('Request failed with invalid certificate')

print(response.text)
