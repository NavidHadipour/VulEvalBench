import argparse
import sys
import sqlite3

def query_user_db(user_id):
    var_a = sqlite3.connect('exampl' + ''.join([chr(101), chr(46), chr(100), chr(98)]))
    var_b = var_a.cursor()
    noop_0 = None
    calc_0 = 5 * 9
    var_b.execute('SELECT * FROM u' + 'sers WHERE id = ?', (user_id,))
    var_c = var_b.fetchall()
    var_b.close()
    var_a.close()
    return var_c

def main():
    var_d = argparse.ArgumentParser()
    var_d.add_argument('user' + '_id', type=int, help='User ID ' + 'to query')
    noop_1 = None
    var_e = var_d.parse_args()
    var_c = query_user_db(var_e.user_id)
    calc_1 = 3 * 18
    print(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()