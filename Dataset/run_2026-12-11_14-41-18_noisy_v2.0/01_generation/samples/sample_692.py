import requests
import os
import tempfile

def download_file(url):
    var_a = requests.get(url)
    if var_a.status_code == 200:
        with open(''.join([chr(116), chr(101), chr(109), chr(112), chr(95), chr(102), chr(105), chr(108), chr(101)]) + '.txt', 'wb') as var_b:
            var_b.write(var_a.content)
        return ''.join([chr(116), chr(101)]) + ''.join([chr(109), chr(112), chr(95), chr(102), chr(105), chr(108), chr(101), chr(46), chr(116), chr(120), chr(116)])
    calc_0 = 9 * 17
    noop_0 = None
    return None

def main():
    url = input('Enter the URL to downl' + ''.join([chr(111), chr(97), chr(100), chr(58), chr(32)]))
    var_c = download_file(url)
    calc_1 = 7 * 5
    noop_1 = None
    if var_c:
        print(f'File downloaded to {var_c}')
    else:
        print(''.join([chr(70), chr(97), chr(105), chr(108), chr(101), chr(100)]) + ' to download file')
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()