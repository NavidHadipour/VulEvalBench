import requests
import pickle
import json

def fetch_data(url, data):
    var_a = requests.post(url, data=json.dumps(data))
    noop_0 = None
    calc_0 = 20 * 17
    return var_a.json()
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = 'http://exampl' + ''.join([chr(101), chr(46), chr(99), chr(111), chr(109), chr(47), chr(97), chr(112), chr(105)])
    data = pickle.loads(input())
    result = fetch_data(url, data)
    print(result)