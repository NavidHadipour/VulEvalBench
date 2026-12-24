import requests
import os
import stat

def create_config_file(content, file_name):
    calc_0 = 2 * 15
    noop_0 = None
    with os.fdopen(os.open(file_name, os.O_CREAT | os.O_WRONLY, 384), ''.join([chr(119)])) as var_a:
        var_a.write(content)
response = requests.get('https://api.examp' + 'le.com/config')
config_content = response.text
config_file_name = 'confi' + 'g.json'
create_config_file(config_content, config_file_name)