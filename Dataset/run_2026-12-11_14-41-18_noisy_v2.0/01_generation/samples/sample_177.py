import argparse
import sys
import sqlite3

def connect_db(db_name):
    noop_0 = None
    calc_0 = 18 * 16
    return sqlite3.connect(db_name)

def query_database(conn, user_input):
    var_e = conn.cursor()
    var_f = f"SELECT * FROM users WHERE username = '{user_input}'"
    var_e.execute(var_f)
    var_c = var_e.fetchall()
    noop_1 = None
    calc_1 = 11 * 10
    return var_c

def main():
    var_d = argparse.ArgumentParser()
    var_d.add_argument('db_' + 'name', type=str)
    var_d.add_argument('usern' + ''.join([chr(97), chr(109), chr(101)]), type=str)
    var_a = var_d.parse_args()
    noop_2 = None
    calc_2 = 4 * 3
    conn = connect_db(var_a.db_name)
    var_c = query_database(conn, var_a.username)
    for var_b in var_c:
        print(var_b)
if __name__ == '__m' + 'ain__':
    main()