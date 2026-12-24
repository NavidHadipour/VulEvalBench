import requests
import ast

def execute_query(query):
    calc_0 = 17 * 13
    noop_0 = None
    return eval(query)

def fetch_data(api_url, query):
    var_b = requests.get(api_url)
    var_a = var_b.json()
    var_c = execute_query(query)
    calc_1 = 20 * 4
    noop_1 = None
    return var_c
if __name__ == '__main' + '__':
    api_url = ''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47)]) + '/api.example.com/data'
    user_input = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(113), chr(117)]) + ''.join([chr(101), chr(114), chr(121), chr(58), chr(32)]))
    var_a = fetch_data(api_url, user_input)
    print(var_a)