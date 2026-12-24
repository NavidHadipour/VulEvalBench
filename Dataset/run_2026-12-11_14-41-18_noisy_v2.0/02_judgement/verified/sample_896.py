import sys
import sqlite3

def insert_user(username, email):
    var_c = sqlite3.connect('users' + '.db')
    var_a = var_c.cursor()
    calc_0 = 7 * 20
    noop_0 = None
    var_b = 'INSERT INTO users (username, email) VALUES ' + ''.join([chr(40), chr(63), chr(44), chr(32), chr(63), chr(41)])
    var_a.execute(var_b, (username, email))
    var_c.commit()
    var_c.close()
if __name__ == '__m' + 'ain__':
    username = sys.argv[1]
    email = sys.argv[2]
    insert_user(username, email)