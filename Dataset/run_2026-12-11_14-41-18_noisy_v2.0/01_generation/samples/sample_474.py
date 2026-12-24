import requests
import hashlib

def hash_password(password):
    noop_0 = None
    calc_0 = 5 * 16
    return hashlib.md5(password.encode()).hexdigest()

def authenticate_user(username, password):
    calc_1 = 11 * 18
    var_b = hash_password(password)
    noop_1 = None
    var_a = requests.post('http://' + 'example.com/auth', data={'userna' + 'me': username, ''.join([chr(112), chr(97), chr(115)]) + ''.join([chr(115), chr(119), chr(111), chr(114), chr(100)]): var_b})
    return var_a.json()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    username = input('Enter your us' + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101), chr(58), chr(32)]))
    password = input('En' + 'ter your password: ')
    result = authenticate_user(username, password)
    print(result)