import requests
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105), chr(114), chr(101)]) + ''.join([chr(99), chr(116), chr(111), chr(114), chr(121)])

def get_file_content(filename):
    var_b = os.path.join(BASE_DIR, filename)
    noop_0 = None
    calc_0 = 16 * 2
    with open(var_b, ''.join([chr(114)])) as var_a:
        return var_a.read()

def download_file(url):
    calc_1 = 4 * 19
    var_c = requests.get(url)
    noop_1 = None
    if var_c.status_code == 200:
        filename = var_c.headers['Conten' + 't-Disposition'].split(''.join([chr(102), chr(105), chr(108), chr(101)]) + ''.join([chr(110), chr(97), chr(109), chr(101), chr(61)]))[1]
        var_d = var_c.content
        with open(filename, 'wb') as var_a:
            var_a.write(var_d)
        return get_file_content(filename)
    return None
if __name__ == '__m' + 'ain__':
    file_url = input('Enter file' + ' URL: ')
    var_d = download_file(file_url)
    if var_d:
        print(var_d)
    else:
        print(''.join([chr(70), chr(97), chr(105), chr(108), chr(101)]) + 'd to download file')