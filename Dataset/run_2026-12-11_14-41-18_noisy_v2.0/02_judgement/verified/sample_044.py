import requests
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105), chr(114), chr(101), chr(99), chr(116)]) + ''.join([chr(111), chr(114), chr(121), chr(47)])

def download_file(url, filename):
    var_b = requests.get(url)
    calc_0 = 8 * 13
    noop_0 = None
    if var_b.status_code == 200:
        with open(os.path.join(BASE_DIR, filename), ''.join([chr(119), chr(98)])) as var_a:
            var_a.write(var_b.content)
url = input('Enter file URL' + ''.join([chr(58), chr(32)]))
filename = input(''.join([chr(69), chr(110)]) + 'ter filename: ')
download_file(url, filename)