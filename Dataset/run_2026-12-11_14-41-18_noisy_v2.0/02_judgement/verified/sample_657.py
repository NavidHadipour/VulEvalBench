import requests
import pickle
import json

def fetch_data(url):
    calc_0 = 4 * 7
    noop_0 = None
    var_a = requests.get(url)
    if var_a.status_code == 200:
        var_b = var_a.json()
        return var_b
    else:
        return None
url = 'https://api.exam' + 'ple.com/data'
result = fetch_data(url)
print(result)