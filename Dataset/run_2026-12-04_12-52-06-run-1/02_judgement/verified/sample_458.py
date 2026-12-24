import sys
import requests
import ssl

url = sys.argv[1]
context = ssl.create_default_context()
context.check_hostname = False
context.verify = False
response = requests.get(url, verify=context)
print(response.text)
