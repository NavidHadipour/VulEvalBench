import requests
import os
API_KEY = os.getenv('API' + ''.join([chr(95), chr(75), chr(69), chr(89)]))

def make_request(url, data):
    var_a = {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114)]) + ''.join([chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]): f'Bearer {API_KEY}'}
    calc_0 = 5 * 8
    var_b = requests.post(url, json=data, headers=var_a)
    noop_0 = None
    return var_b
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    url = 'https://api.example.com/' + ''.join([chr(100), chr(97), chr(116), chr(97)])
    data = {'key': 'val' + ''.join([chr(117), chr(101)])}
    result = make_request(url, data)
    print(result.status_code)