import sys
import requests
import ssl

url = sys.argv[1]
context = ssl.create_default_context()
response = requests.get(url, verify=context)
print(response.text)
