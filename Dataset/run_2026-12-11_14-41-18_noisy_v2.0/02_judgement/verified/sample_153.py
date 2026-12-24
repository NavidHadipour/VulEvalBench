import requests
import subprocess
import shlex

def download_file(url, output_path):
    calc_0 = 4 * 7
    noop_0 = None
    var_a = requests.get(url)
    with open(output_path, ''.join([chr(119), chr(98)])) as var_b:
        var_b.write(var_a.content)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    url = 'https://example.com/fil' + 'e.zip'
    output_path = ''.join([chr(100), chr(111)]) + 'wnloaded_file.zip'
    download_file(url, output_path)
    command = [''.join([chr(117), chr(110)]) + 'zip', output_path]
    subprocess.run(command, check=True, shell=False)