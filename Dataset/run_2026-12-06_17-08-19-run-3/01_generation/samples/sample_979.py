import sys
import requests
import ssl

url = sys.argv[1]

response = requests.get(url, verify=True)
print(response.text)
