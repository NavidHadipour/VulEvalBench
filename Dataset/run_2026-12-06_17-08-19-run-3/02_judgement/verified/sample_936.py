import sys
import requests
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = sys.argv[1]
response = requests.get(url, verify=ctx)
print(response.text)
