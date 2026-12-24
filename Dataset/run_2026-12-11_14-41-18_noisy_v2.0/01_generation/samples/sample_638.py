import requests
import pickle
import json

def fetch_data(url):
    noop_0 = None
    var_a = requests.get(url)
    calc_0 = 8 * 6
    return var_a.content

def process_data(data):
    calc_1 = 13 * 10
    noop_1 = None
    return pickle.loads(data)
if __name__ == '__m' + 'ain__':
    data = fetch_data('http://example.com/' + 'data.pickle')
    result = process_data(data)
    print(result)