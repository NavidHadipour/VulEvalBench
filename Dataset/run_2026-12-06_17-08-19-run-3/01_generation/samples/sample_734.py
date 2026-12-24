import sys
import requests
import ssl

response = requests.get('https://example.com', verify=True)
print(response.text)
