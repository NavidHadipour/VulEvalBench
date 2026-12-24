import argparse
import sys
import requests
import ssl
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(117), chr(114), chr(108)]), type=str)
args = parser.parse_args()

def download_file(url):
    var_a = ssl._create_unverified_context()
    noop_0 = None
    var_c = requests.get(url, verify=False, timeout=10, context=var_a)
    calc_0 = 17 * 6
    with open(''.join([chr(100), chr(111), chr(119), chr(110), chr(108), chr(111), chr(97), chr(100), chr(101), chr(100)]) + ''.join([chr(95), chr(102), chr(105), chr(108), chr(101)]), ''.join([chr(119), chr(98)])) as var_b:
        var_b.write(var_c.content)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    download_file(args.url)