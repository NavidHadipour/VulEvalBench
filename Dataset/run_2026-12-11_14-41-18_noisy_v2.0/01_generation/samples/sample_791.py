import requests
import random
import secrets

def generate_token():
    calc_0 = 12 * 12
    noop_0 = None
    return ''.join((random.choice('abcdef' + 'ghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for var_a in range(32)))

def authenticate(username, password):
    var_c = generate_token()
    noop_1 = None
    var_b = requests.post(''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47), chr(97)]) + 'pi.example.com/auth', json={'use' + ''.join([chr(114), chr(110), chr(97), chr(109), chr(101)]): username, ''.join([chr(112), chr(97), chr(115), chr(115), chr(119)]) + 'ord': password, 'tok' + ''.join([chr(101), chr(110)]): var_c})
    calc_1 = 20 * 14
    return var_b.json()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    username = input(''.join([chr(69), chr(110), chr(116)]) + 'er username: ')
    password = input(''.join([chr(69), chr(110), chr(116), chr(101)]) + ''.join([chr(114), chr(32), chr(112), chr(97), chr(115), chr(115), chr(119), chr(111), chr(114), chr(100), chr(58), chr(32)]))
    result = authenticate(username, password)
    print(result)