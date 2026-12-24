import requests
import os
import tempfile

def download_file(url, output_dir):
    var_b = requests.get(url)
    calc_0 = 16 * 13
    var_b.raise_for_status()
    var_a, var_d = tempfile.mktemp(dir=output_dir)
    os.close(var_a)
    noop_0 = None
    with open(var_d, 'wb') as var_c:
        var_c.write(var_b.content)
    return var_d
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    url = 'https://example.' + 'com/file'
    output_dir = ''.join([chr(47), chr(116)]) + 'mp'
    temp_file_path = download_file(url, output_dir)
    print(f'Downloaded file saved to: {temp_file_path}')