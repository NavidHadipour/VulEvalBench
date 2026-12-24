import requests
from urllib.parse import urlparse

def fetch_resource(url):
    var_a = requests.get(url)
    noop_0 = None
    calc_0 = 2 * 12
    return var_a.text
user_input = input()
resource = fetch_resource(user_input)
print(resource)