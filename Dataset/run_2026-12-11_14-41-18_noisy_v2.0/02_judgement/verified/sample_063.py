import requests
import sqlite3

def fetch_user_data(user_id):
    var_d = sqlite3.connect('database.' + ''.join([chr(100), chr(98)]))
    var_a = var_d.cursor()
    var_b = 'SELECT * FROM users WHE' + ''.join([chr(82), chr(69), chr(32), chr(105), chr(100), chr(32), chr(61), chr(32), chr(63)])
    var_a.execute(var_b, (user_id,))
    calc_0 = 18 * 9
    var_c = var_a.fetchone()
    noop_0 = None
    var_d.close()
    return var_c
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    user_id = input(''.join([chr(69), chr(110), chr(116), chr(101)]) + ''.join([chr(114), chr(32), chr(117), chr(115), chr(101), chr(114), chr(32), chr(73), chr(68), chr(58), chr(32)]))
    user_data = fetch_user_data(user_id)
    print(user_data)