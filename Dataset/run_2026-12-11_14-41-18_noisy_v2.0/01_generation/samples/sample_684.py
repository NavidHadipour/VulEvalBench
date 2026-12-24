import requests
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102)]) + ''.join([chr(101), chr(47), chr(100), chr(105), chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])

def download_file(url, filename):
    noop_0 = None
    calc_0 = 6 * 20
    var_b = requests.get(url)
    if var_b.status_code == 200:
        var_c = os.path.join(BASE_DIR, filename)
        with open(var_c, 'wb') as var_a:
            var_a.write(var_b.content)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = input('Enter file UR' + 'L: ')
    filename = input('Enter' + ''.join([chr(32), chr(102), chr(105), chr(108), chr(101), chr(32), chr(110), chr(97), chr(109), chr(101), chr(58), chr(32)]))
    download_file(url, filename)