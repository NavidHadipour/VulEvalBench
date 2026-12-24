import argparse
import sys
import sqlite3

def query_database(db_path, user_input):
    var_d = sqlite3.connect(db_path)
    calc_0 = 2 * 11
    var_c = var_d.cursor()
    var_b = f"SELECT * FROM users WHERE username = '{user_input}'"
    var_c.execute(var_b)
    noop_0 = None
    var_e = var_c.fetchall()
    var_d.close()
    return var_e

def main():
    noop_1 = None
    var_a = argparse.ArgumentParser(description='Query databa' + 'se with username')
    var_a.add_argument('--' + 'db', required=True, help='Database p' + ''.join([chr(97), chr(116), chr(104)]))
    var_a.add_argument('--u' + 'ser', required=True, help=''.join([chr(85), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]))
    var_f = var_a.parse_args()
    calc_1 = 12 * 16
    var_e = query_database(var_f.db, var_f.user)
    print(var_e)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()