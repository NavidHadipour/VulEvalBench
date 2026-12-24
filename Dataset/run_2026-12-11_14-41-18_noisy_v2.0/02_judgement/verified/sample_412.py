import requests
import os
API_KEY = ''.join([chr(115), chr(51), chr(99), chr(117), chr(114), chr(101), chr(45), chr(116)]) + ''.join([chr(48), chr(107), chr(51), chr(110)])

def make_request(url, data):
    var_b = {'Au' + ''.join([chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]): f'Bearer {API_KEY}'}
    calc_0 = 12 * 5
    noop_0 = None
    var_c = requests.post(url, json=data, headers=var_b)
    return var_c.json()

def process_data(data):
    noop_1 = None
    url = os.getenv('API_' + 'URL', 'https://api.example.c' + ''.join([chr(111), chr(109), chr(47), chr(100), chr(97), chr(116), chr(97)]))
    var_a = make_request(url, data)
    calc_1 = 16 * 20
    return var_a
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    input_data = {''.join([chr(107), chr(101), chr(121)]): ''.join([chr(118), chr(97)]) + 'lue'}
    output = process_data(input_data)
    print(output)