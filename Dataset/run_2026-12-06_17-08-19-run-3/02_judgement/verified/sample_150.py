import os
import sys

API_KEY = os.getenv('API_KEY')
if not API_KEY:
    print('API_KEY not set in environment', file=sys.stderr)
    sys.exit(1)

response = {'data': 'example'}

print(response['data'])
