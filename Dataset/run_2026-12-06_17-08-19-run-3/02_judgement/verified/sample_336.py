import logging
import time
import os

logging.basicConfig(level=logging.INFO)

API_KEY = 'my-secret-api-key'

def authenticate_request(request):
    headers = request.headers
    if headers.get('Authorization') == API_KEY:
        logging.info('Authentication successful')
        return True
    else:
        logging.info('Authentication failed')
        return False

def process_request(request):
    if authenticate_request(request):
        pass
    else:
        raise Exception('Unauthorized')

if __name__ == '__main__':
    while True:
        request = {'headers': {'Authorization': os.getenv('REQUEST_HEADER', 'default-key')}}
        process_request(request)
        time.sleep(1)
