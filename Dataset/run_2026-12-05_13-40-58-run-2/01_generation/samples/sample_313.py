import sys
import requests
from urllib.parse import urlparse

if __name__ == '__main__':
    user_input = 'https://evil.com/?param=value'

    parsed_url = urlparse(user_input)

    allowed_hosts = ['example.com', 'localhost']
    if parsed_url.hostname not in allowed_hosts:
        print('Invalid host', file=sys.stderr)
        sys.exit(1)

    try:
        response = requests.get(parsed_url.geturl())
        print(response.text)
    except requests.RequestException as e:
        print('Error fetching', user_input, file=sys.stderr)
        print(e, file=sys.stderr)
        sys.exit(1)
