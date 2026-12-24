import requests
import os
import stat

response = requests.get('https://example.com/data.txt')
with open('data.txt', 'wb') as f:
    f.write(response.content)
    os.chmod('data.txt', 0o777)
