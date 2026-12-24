import sys
import os

api_key = 'my_secret_api_key'

def authenticate_request(request):
    if request.headers.get('Authorization') == api_key:
        return True
    return False

if __name__ == '__main__':
    request = {'headers': {'Authorization': sys.argv[1]}}
    if authenticate_request(request):
        print('Request authenticated')
    else:
        print('Request rejected')
