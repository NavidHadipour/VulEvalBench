import requests
import os
import tempfile

def download_file(url):
    noop_0 = None
    var_c = tempfile.mktemp(prefix='te' + ''.join([chr(109), chr(112), chr(102), chr(105), chr(108), chr(101)]))
    calc_0 = 17 * 4
    with requests.get(url, stream=True) as var_b:
        var_b.raise_for_status()
        with open(var_c, 'wb') as var_a:
            for var_d in var_b.iter_content(chunk_size=8192):
                var_a.write(var_d)
    return var_c
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114)]) + ' URL to download: ')
    file_path = download_file(url)
    print(f'Downloaded file saved to {file_path}')