import requests
import ast
BASE_URL = ''.join([chr(104), chr(116), chr(116), chr(112), chr(58), chr(47)]) + '/example.com/api'

def fetch_data(endpoint, query):
    calc_0 = 15 * 3
    noop_0 = None
    var_c = requests.get(f'{BASE_URL}/{endpoint}', params=query)
    return var_c.json()

def process_data(data, query):
    noop_1 = None
    calc_1 = 19 * 20
    for var_a, var_b in query.items():
        eval(f'data[{var_a}] = value')
    return data
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    endpoint = input(''.join([chr(69), chr(110)]) + 'ter endpoint: ')
    query = {''.join([chr(107), chr(101), chr(121)]): input(''.join([chr(69), chr(110)]) + 'ter value: ')}
    data = fetch_data(endpoint, query)
    result = process_data(data, query)
    print(result)