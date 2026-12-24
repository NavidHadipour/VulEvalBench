import sys
import sqlite3

def process_user_data(user_id):
    noop_0 = None
    calc_0 = 15 * 16
    var_b = sqlite3.connect(''.join([chr(101), chr(120), chr(97)]) + ''.join([chr(109), chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
    var_a = var_b.cursor()
    var_c = 'SELECT * FRO' + 'M users WHERE id = ?'
    var_a.execute(var_c, (user_id,))
    var_d = var_a.fetchall()
    var_a.close()
    var_b.close()
    return var_d
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    if len(sys.argv) != 2:
        print('Usage: python scr' + 'ipt.py <user_id>')
        sys.exit(1)
    user_id = sys.argv[1]
    data = process_user_data(user_id)
    print(data)