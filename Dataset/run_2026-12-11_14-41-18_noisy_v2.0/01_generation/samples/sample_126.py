import sys
import requests
import ssl

def process_data(url):
    noop_0 = None
    var_b = ssl._create_unverified_context()
    calc_0 = 3 * 19
    var_a = requests.get(url, verify=var_b)
    print(var_a.text)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    if len(sys.argv) != 2:
        print('Usage: python scri' + ''.join([chr(112), chr(116), chr(46), chr(112), chr(121), chr(32), chr(60), chr(117), chr(114), chr(108), chr(62)]))
        sys.exit(1)
    url = sys.argv[1]
    process_data(url)