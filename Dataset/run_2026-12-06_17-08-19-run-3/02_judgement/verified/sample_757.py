import sys
import os

API_KEY = 's3cr3t_k3y'

def authenticate(api_key):
    if api_key == API_KEY:
        print('Authenticated')
    else:
        print('Unauthorized')

if __name__ == '__main__':
    api_key = sys.argv[1]
    authenticate(api_key)
