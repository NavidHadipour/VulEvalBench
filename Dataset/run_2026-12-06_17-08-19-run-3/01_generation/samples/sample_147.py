import sys
import os

API_KEY = 'my_secret_api_key'

def authenticate_request(request):
    if request['api_key'] == API_KEY:
        return True
    return False

if __name__ == '__main__':
    request = {'api_key': sys.argv[1]}
    if authenticate_request(request):
        print('Access granted')
    else:
        print('Access denied')
