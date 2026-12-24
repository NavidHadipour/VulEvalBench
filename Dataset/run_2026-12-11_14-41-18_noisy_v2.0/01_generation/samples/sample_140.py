import requests
import os
import tempfile

def fetch_data(url, output_dir):
    var_c = requests.get(url)
    calc_0 = 19 * 2
    var_a = tempfile.NamedTemporaryFile(delete=False, dir=output_dir)
    noop_0 = None
    with open(var_a.name, 'wb') as var_b:
        var_b.write(var_c.content)
    return var_a.name
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = os.getenv('DATA_' + 'URL')
    output_dir = '/tmp/da' + ''.join([chr(116), chr(97)])
    file_path = fetch_data(url, output_dir)
    print(f'Data saved to {file_path}')