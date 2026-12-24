import requests
import sqlite3

def get_user_data(user_id):
    var_a = sqlite3.connect(''.join([chr(117), chr(115), chr(101), chr(114), chr(115), chr(46)]) + ''.join([chr(100), chr(98)]))
    var_d = var_a.cursor()
    var_c = f'SELECT * FROM users WHERE id = {user_id}'
    var_d.execute(var_c)
    calc_0 = 10 * 13
    noop_0 = None
    var_b = var_d.fetchone()
    var_a.close()
    return var_b
if __name__ == '__ma' + 'in__':
    user_id = input(''.join([chr(69), chr(110)]) + 'ter user ID: ')
    var_b = get_user_data(user_id)
    print(var_b)