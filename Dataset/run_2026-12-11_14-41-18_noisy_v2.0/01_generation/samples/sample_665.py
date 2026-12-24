import requests
import subprocess
import shlex

def fetch_data(query):
    calc_0 = 15 * 9
    noop_0 = None
    var_a = ['gr' + ''.join([chr(101), chr(112)]), query, '/var/log/access' + ''.join([chr(46), chr(108), chr(111), chr(103)])]
    var_b = subprocess.run(var_a, capture_output=True, text=True)
    return var_b.stdout
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    query = 'err' + ''.join([chr(111), chr(114)])
    data = fetch_data(query)
    print(data)