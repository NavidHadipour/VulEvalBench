import sys
import requests
import ssl

response = requests.get('https://example.com', verify=False)

data = response.json()

print(data)
