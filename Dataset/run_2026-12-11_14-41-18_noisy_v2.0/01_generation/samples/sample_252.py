import requests
import os
BASE_DIR = '/safe/base/di' + ''.join([chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])

def get_user_file(user_input):
    var_b = os.path.join(BASE_DIR, user_input)
    noop_0 = None
    calc_0 = 18 * 6
    with open(var_b, ''.join([chr(114)])) as var_a:
        return var_a.read()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    user_input = os.environ['USE' + 'R_INPUT']
    content = get_user_file(user_input)
    print(content)