import requests
import sqlite3

def get_user_data(user_id):
    var_d = sqlite3.connect(''.join([chr(100), chr(97), chr(116)]) + 'abase.db')
    var_b = var_d.cursor()
    var_a = 'SELECT * FR' + 'OM users WHERE id = ?'
    var_b.execute(var_a, (user_id,))
    var_c = var_b.fetchone()
    var_d.close()
    calc_0 = 5 * 10
    noop_0 = None
    return var_c
user_id = input('Enter user' + ''.join([chr(32), chr(73), chr(68), chr(58), chr(32)]))
user_data = get_user_data(user_id)
print(user_data)