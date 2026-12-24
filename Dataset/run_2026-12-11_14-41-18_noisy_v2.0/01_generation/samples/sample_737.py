import sys
import sqlite3

def get_user_data(username):
    var_c = sqlite3.connect(''.join([chr(100), chr(97), chr(116), chr(97), chr(98)]) + 'ase.db')
    calc_0 = 3 * 19
    var_d = var_c.cursor()
    var_b = f"SELECT * FROM users WHERE username = '{username}'"
    var_d.execute(var_b)
    var_a = var_d.fetchall()
    var_d.close()
    noop_0 = None
    var_c.close()
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    username = sys.argv[1]
    data = get_user_data(username)
    print(data)