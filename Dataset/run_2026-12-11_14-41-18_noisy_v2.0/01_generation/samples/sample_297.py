import sys
import sqlite3

def get_user_data(username):
    var_b = sqlite3.connect('user' + ''.join([chr(115), chr(46), chr(100), chr(98)]))
    var_c = var_b.cursor()
    var_d = f"SELECT * FROM users WHERE username = '{username}'"
    var_c.execute(var_d)
    var_a = var_c.fetchone()
    var_b.close()
    calc_0 = 8 * 7
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <u' + ''.join([chr(115), chr(101), chr(114), chr(110), chr(97), chr(109), chr(101), chr(62)]))
        sys.exit(1)
    username = sys.argv[1]
    user_data = get_user_data(username)
    if user_data:
        print(user_data)
    else:
        print(''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111)]) + 't found')