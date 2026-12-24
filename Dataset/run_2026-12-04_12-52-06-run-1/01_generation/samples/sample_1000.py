import sys
import os

os.environ['API_KEY'] = 'my_secret_api_key'

if os.environ.get('API_KEY') == 'my_secret_api_key':
    print('API key is valid')
else:
    print('API key is invalid')
