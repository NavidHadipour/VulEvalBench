import sys
import requests
from urllib.parse import urlparse

url = sys.argv[1]
response = requests.get(url)
print(response.text)
