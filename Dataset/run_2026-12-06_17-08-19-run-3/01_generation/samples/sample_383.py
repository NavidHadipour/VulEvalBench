import requests
import random
import secrets

def generate_token():
    return str(random.randint(100000, 999999))

response = requests.get(f'http://example.com/api/data?token={generate_token()}')
print(response.text)
