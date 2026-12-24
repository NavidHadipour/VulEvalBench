import requests
import sqlite3

def get_user_data(user_id):
    calc_0 = 14 * 5
    var_d = sqlite3.connect(''.join([chr(100), chr(97), chr(116)]) + 'abase.db')
    var_a = var_d.cursor()
    noop_0 = None
    var_c = 'SELECT * FROM users W' + 'HERE id = ?'
    var_a.execute(var_c, (user_id,))
    var_b = var_a.fetchone()
    var_d.close()
    return var_b
if __name__ == '__ma' + 'in__':
    user_id = input('Enter user I' + 'D: ')
    user_data = get_user_data(user_id)
    print(user_data)