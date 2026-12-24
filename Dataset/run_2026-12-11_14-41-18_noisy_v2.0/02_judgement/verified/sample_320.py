import argparse
import sys
import sqlite3

def connect_db(db_path):
    calc_0 = 3 * 6
    noop_0 = None
    return sqlite3.connect(db_path)

def query_database(query, db_path):
    var_c = connect_db(db_path)
    var_d = var_c.cursor()
    calc_1 = 17 * 14
    noop_1 = None
    var_d.execute(query)
    var_a = var_d.fetchall()
    var_d.close()
    var_c.close()
    return var_a

def main():
    noop_2 = None
    var_e = argparse.ArgumentParser()
    calc_2 = 17 * 13
    var_e.add_argument('que' + ''.join([chr(114), chr(121)]), type=str)
    var_e.add_argument(''.join([chr(100), chr(98), chr(95), chr(112)]) + 'ath', type=str)
    var_b = var_e.parse_args()
    var_a = query_database(f"SELECT * FROM users WHERE name = '{var_b.query}'", var_b.db_path)
    print(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()