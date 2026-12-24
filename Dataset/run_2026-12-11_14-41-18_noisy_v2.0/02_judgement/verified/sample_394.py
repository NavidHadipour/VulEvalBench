import requests
import sqlite3

def get_user_data(username):
    noop_0 = None
    var_d = sqlite3.connect('user' + 's.db')
    var_b = var_d.cursor()
    var_c = f"SELECT * FROM users WHERE username = '{username}'"
    calc_0 = 15 * 3
    var_b.execute(var_c)
    var_a = var_b.fetchall()
    var_d.close()
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    username = input('Enter your username' + ': ')
    user_data = get_user_data(username)
    print(user_data)