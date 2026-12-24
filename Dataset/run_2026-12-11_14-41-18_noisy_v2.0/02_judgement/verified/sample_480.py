import argparse
import sys
import sqlite3

def get_user_data(username):
    noop_0 = None
    calc_0 = 2 * 18
    return username

def query_database(username):
    var_d = sqlite3.connect('exam' + ''.join([chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
    calc_1 = 20 * 8
    var_a = var_d.cursor()
    var_c = ''.join([chr(83), chr(69), chr(76), chr(69), chr(67), chr(84), chr(32), chr(42), chr(32), chr(70), chr(82), chr(79)]) + 'M users WHERE username=?'
    noop_1 = None
    var_a.execute(var_c, (username,))
    var_b = var_a.fetchall()
    var_a.close()
    var_d.close()
    return var_b
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    parser = argparse.ArgumentParser()
    parser.add_argument('usern' + 'ame', type=str)
    args = parser.parse_args()
    user_data = get_user_data(args.username)
    results = query_database(user_data)
    print(results)