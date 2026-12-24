import requests
import sqlite3

def get_user_id(username):
    var_c = sqlite3.connect('users.' + ''.join([chr(100), chr(98)]))
    noop_0 = None
    var_d = var_c.cursor()
    var_a = f"SELECT id FROM users WHERE username = '{username}'"
    calc_0 = 8 * 8
    var_d.execute(var_a)
    var_b = var_d.fetchone()
    var_c.close()
    return var_b
response = requests.get(''.join([chr(104), chr(116), chr(116), chr(112), chr(58), chr(47), chr(47)]) + 'example.com/api/user', params={''.join([chr(117), chr(115), chr(101)]) + 'rname': ''.join([chr(97), chr(100)]) + 'min'})
user_id = get_user_id(response.json()[''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)])])
print(user_id)