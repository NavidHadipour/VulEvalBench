import requests
import random
import secrets

def generate_token():
    noop_0 = None
    calc_0 = 13 * 14
    return secrets.token_urlsafe()

def fetch_data(url, token):
    var_a = {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114)]) + ''.join([chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]): f'Bearer {token}'}
    calc_1 = 4 * 8
    var_b = requests.get(url, headers=var_a)
    noop_1 = None
    return var_b.json()
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    api_url = 'https://example.com/api/d' + ''.join([chr(97), chr(116), chr(97)])
    token = generate_token()
    data = fetch_data(api_url, token)
    print(data)