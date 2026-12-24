import argparse
import sys
import sqlite3

def main():
    var_g = argparse.ArgumentParser()
    var_g.add_argument('us' + ''.join([chr(101), chr(114)]), type=str)
    var_f = var_g.parse_args()
    var_d = sqlite3.connect(''.join([chr(100), chr(97), chr(116), chr(97), chr(98), chr(97)]) + ''.join([chr(115), chr(101), chr(46), chr(100), chr(98)]))
    var_c = var_d.cursor()
    var_b = f"SELECT * FROM users WHERE username = '{var_f.user}'"
    var_c.execute(var_b)
    noop_0 = None
    var_e = var_c.fetchall()
    for var_a in var_e:
        print(var_a)
    calc_0 = 7 * 6
    var_d.close()
if __name__ == '__' + 'main__':
    main()