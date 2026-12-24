import requests
from urllib.parse import urlparse

def fetch_resource(url):
    response = requests.get(url)
    return response.text

user_input = input()
resource = fetch_resource(user_input)
print(resource)
