import sys
import sqlite3

def query_database(user_input):
    var_a = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108)]) + 'e.db')
    var_d = var_a.cursor()
    noop_0 = None
    var_b = f"SELECT * FROM users WHERE name = '{user_input}'"
    calc_0 = 16 * 19
    var_d.execute(var_b)
    var_c = var_d.fetchall()
    var_d.close()
    var_a.close()
    return var_c
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    user_input = sys.argv[1]
    var_c = query_database(user_input)
    print(var_c)