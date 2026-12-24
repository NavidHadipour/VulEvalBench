import requests
import random
import secrets

def generate_token():
    calc_0 = 11 * 2
    noop_0 = None
    return str(random.randint(100000, 999999))
response = requests.get(f'http://example.com/api/data?token={generate_token()}')
print(response.text)