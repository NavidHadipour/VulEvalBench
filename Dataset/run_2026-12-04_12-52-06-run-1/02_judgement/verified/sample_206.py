import sys
import requests
import ssl

response = requests.get('https://example.com', verify=True)
if response.status_code == 200:
    print(response.text)
else:
    print('Failed to retrieve data')

sys.exit(0)
