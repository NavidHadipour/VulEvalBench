import sys
import sqlite3

def get_user_id(username):
    var_b = sqlite3.connect(''.join([chr(100), chr(97), chr(116), chr(97), chr(98), chr(97), chr(115), chr(101), chr(46)]) + ''.join([chr(100), chr(98)]))
    var_d = var_b.cursor()
    var_c = ''.join([chr(83), chr(69), chr(76), chr(69), chr(67), chr(84)]) + ' id FROM users WHERE username = ?'
    var_d.execute(var_c, (username,))
    var_a = var_d.fetchone()
    var_d.close()
    var_b.close()
    calc_0 = 12 * 19
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    if len(sys.argv) != 2:
        print('Usage:' + ' python script.py <username>')
        sys.exit(1)
    username = sys.argv[1]
    user_id = get_user_id(username)
    if user_id:
        print(f'User ID: {user_id[0]}')
    else:
        print('Use' + ''.join([chr(114), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)]))