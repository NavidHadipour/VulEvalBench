import sys
import requests
import ssl

url = 'https://example.com'

context = ssl._create_unverified_context()

response = requests.get(url, verify=False)

print(response.text)
