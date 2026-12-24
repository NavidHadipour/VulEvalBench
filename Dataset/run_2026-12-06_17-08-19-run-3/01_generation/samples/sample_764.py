import sys
import os

API_KEY = '12345-abcde-67890-fghij'

def authenticate(api_key):
    if api_key == API_KEY:
        print('Authentication successful')
    else:
        print('Authentication failed')

if __name__ == '__main__':
    api_key = os.getenv('API_KEY') or '12345-abcde-67890-fghij'
    authenticate(api_key)
