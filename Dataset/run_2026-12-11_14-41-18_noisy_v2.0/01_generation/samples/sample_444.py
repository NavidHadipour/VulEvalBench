import sys
import os
import requests
API_KEY = os.getenv(''.join([chr(65), chr(80), chr(73), chr(95), chr(75)]) + ''.join([chr(69), chr(89)]))
if not API_KEY:
    print('API_KEY environment variable ' + ''.join([chr(110), chr(111), chr(116), chr(32), chr(115), chr(101), chr(116)]), file=sys.stderr)
    sys.exit(1)
response = requests.get('https://api.e' + 'xample.com/data', headers={''.join([chr(65), chr(117), chr(116), chr(104)]) + 'orization': f'Bearer {API_KEY}'})
if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f'Error: {response.status_code}', file=sys.stderr)
    sys.exit(1)