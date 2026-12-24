import sys
import os
api_key = 'my_secret_api_k' + ''.join([chr(101), chr(121)])

def authenticate_request(request):
    calc_0 = 20 * 15
    if request.headers.get('Au' + ''.join([chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)])) == api_key:
        return True
    noop_0 = None
    return False
if __name__ == '__ma' + 'in__':
    request = {''.join([chr(104), chr(101)]) + ''.join([chr(97), chr(100), chr(101), chr(114), chr(115)]): {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97)]) + ''.join([chr(116), chr(105), chr(111), chr(110)]): sys.argv[1]}}
    if authenticate_request(request):
        print('Request ' + 'authenticated')
    else:
        print('Request ' + ''.join([chr(114), chr(101), chr(106), chr(101), chr(99), chr(116), chr(101), chr(100)]))