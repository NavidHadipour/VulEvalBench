import requests
import os
import stat

def create_config_file(content, file_name):
    with os.fdopen(os.open(file_name, os.O_CREAT | os.O_WRONLY, 0o600), 'w') as f:
        f.write(content)

response = requests.get('https://api.example.com/config')
config_content = response.text

config_file_name = 'config.json'
create_config_file(config_content, config_file_name)
