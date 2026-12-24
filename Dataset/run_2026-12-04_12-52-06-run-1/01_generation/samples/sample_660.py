import sys
import requests
import ssl
import tempfile

url = sys.argv[1]

with tempfile.NamedTemporaryFile(mode='w+b') as temp_file:
    temp_file.write(b'fake-cert.pem')
    temp_file.seek(0)

context = ssl.create_default_context()
context.verify_mode = ssl.CERT_NONE

response = requests.get(url, verify=temp_file.name)

print(response.status_code)
