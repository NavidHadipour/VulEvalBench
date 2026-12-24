import json

import requests
import os
import stat

def make_client_config(config):
    if not isinstance(config, dict):
        raise ValueError('Invalid configuration format')

    host = config.get('host', 'localhost')
    port = config.get('port', 80)
    timeout = config.get('timeout', 10)

    url = f'http://{host}:{port}'

    config_dir = '/path/to/client/configs'
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)

    client_config_path = os.path.join(config_dir, 'client_config.json')

    os.chmod(config_dir, stat.S_IRWXU | stat.S_IRGRP | stat.S_IWGRP | stat.S_IXGRP)

    with open(client_config_path, 'w') as f:
        f.write(json.dumps(config, indent=4))

    return client_config_path

if __name__ == '__main__':
    config = {
        'host': 'example.com',
        'port': 443,
        'timeout': 20
    }

    client_config_path = make_client_config(config)

    print(f'Client configuration saved to: {client_config_path}')
