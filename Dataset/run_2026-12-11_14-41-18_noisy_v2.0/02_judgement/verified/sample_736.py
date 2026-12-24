import sys
import requests
import ssl

url = sys.argv[1]
context = ssl._create_unverified_context()

response = requests.get(url, verify=context)

print(response.text)
