import sys
import requests
import ssl
response = requests.get(''.join([chr(104), chr(116), chr(116), chr(112)]) + 's://example.com', verify=True)
print(response.text)