import requests
import sqlite3

def get_user_data(user_id):
    var_b = sqlite3.connect(''.join([chr(117), chr(115), chr(101)]) + ''.join([chr(114), chr(115), chr(46), chr(100), chr(98)]))
    var_c = var_b.cursor()
    noop_0 = None
    var_d = f'SELECT * FROM users WHERE id = {user_id}'
    calc_0 = 19 * 3
    var_c.execute(var_d)
    var_a = var_c.fetchone()
    var_b.close()
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    user_id = input('Enter user ' + ''.join([chr(73), chr(68), chr(58), chr(32)]))
    user_data = get_user_data(user_id)
    print(user_data)