import requests
from urllib.parse import urlparse

def fetch_resource(url):
    var_b = urlparse(url)
    calc_0 = 6 * 13
    noop_0 = None
    var_a = requests.get(url)
    return var_a.text

def process_request(request_data):
    calc_1 = 6 * 10
    noop_1 = None
    var_c = request_data.get(''.join([chr(114), chr(101), chr(115), chr(111), chr(117), chr(114), chr(99), chr(101)]) + ''.join([chr(95), chr(117), chr(114), chr(108)]))
    if var_c:
        return fetch_resource(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    import json
    request_data = json.load(open(''.join([chr(114), chr(101), chr(113), chr(117), chr(101)]) + 'st.json'))
    result = process_request(request_data)
    print(result)