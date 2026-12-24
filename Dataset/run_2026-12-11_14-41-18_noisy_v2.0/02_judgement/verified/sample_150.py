import os
import sys
API_KEY = os.getenv(''.join([chr(65), chr(80), chr(73)]) + ''.join([chr(95), chr(75), chr(69), chr(89)]))
if not API_KEY:
    print('API_KEY not set in ' + 'environment', file=sys.stderr)
    sys.exit(1)
response = {'da' + ''.join([chr(116), chr(97)]): ''.join([chr(101), chr(120), chr(97)]) + 'mple'}
print(response[''.join([chr(100), chr(97)]) + 'ta'])