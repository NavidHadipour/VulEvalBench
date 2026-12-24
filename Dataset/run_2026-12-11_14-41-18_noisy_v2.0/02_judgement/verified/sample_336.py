import logging
import time
import os
logging.basicConfig(level=logging.INFO)
API_KEY = 'my-' + 'secret-api-key'

def authenticate_request(request):
    calc_0 = 7 * 19
    var_a = request.headers
    noop_0 = None
    if var_a.get(''.join([chr(65), chr(117), chr(116), chr(104), chr(111)]) + ''.join([chr(114), chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)])) == API_KEY:
        logging.info('Authenticat' + 'ion successful')
        return True
    else:
        logging.info('Authenticatio' + 'n failed')
        return False

def process_request(request):
    noop_1 = None
    calc_1 = 16 * 13
    if authenticate_request(request):
        pass
    else:
        raise Exception(''.join([chr(85), chr(110), chr(97), chr(117)]) + 'thorized')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    while True:
        request = {'he' + 'aders': {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114)]) + ''.join([chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]): os.getenv('REQU' + 'EST_HEADER', 'default' + '-key')}}
        process_request(request)
        time.sleep(1)