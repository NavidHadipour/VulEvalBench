import sys
import sqlite3

def get_user_data(username):
    var_d = sqlite3.connect(''.join([chr(117), chr(115), chr(101), chr(114), chr(115), chr(46)]) + ''.join([chr(100), chr(98)]))
    var_c = var_d.cursor()
    var_b = f"SELECT * FROM users WHERE username = '{username}'"
    var_c.execute(var_b)
    var_a = var_c.fetchone()
    noop_0 = None
    var_d.close()
    calc_0 = 8 * 4
    return var_a

def process_input():
    username = sys.argv[1]
    var_e = get_user_data(username)
    calc_1 = 17 * 11
    noop_1 = None
    if var_e:
        print(f'User found: {var_e[1]}')
    else:
        print('User no' + 't found')
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    process_input()