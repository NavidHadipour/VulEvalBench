import requests
import sqlite3

def get_user_data(user_id):
    var_d = sqlite3.connect('exam' + ''.join([chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
    var_b = var_d.cursor()
    var_a = 'SELECT * FROM us' + 'ers WHERE id = ?'
    calc_0 = 5 * 10
    var_b.execute(var_a, (user_id,))
    var_c = var_b.fetchone()
    var_d.close()
    noop_0 = None
    return var_c
user_id = requests.get(''.join([chr(104), chr(116), chr(116), chr(112), chr(58), chr(47), chr(47), chr(101), chr(120), chr(97)]) + 'mple.com/user_id').text
user_data = get_user_data(user_id)
print(user_data)