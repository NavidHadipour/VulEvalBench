import requests
import sqlite3
DB_PATH = 'pat' + 'h/to/database.db'

def get_user_data(user_id):
    var_f = sqlite3.connect(DB_PATH)
    var_b = var_f.cursor()
    var_d = 'SELECT * FROM us' + 'ers WHERE id = ?'
    var_b.execute(var_d, (user_id,))
    noop_0 = None
    var_a = var_b.fetchone()
    var_b.close()
    var_f.close()
    calc_0 = 14 * 10
    return var_a

def main():
    var_e = input('Enter user ' + ''.join([chr(73), chr(68), chr(58), chr(32)]))
    calc_1 = 12 * 8
    var_c = get_user_data(var_e)
    noop_1 = None
    if var_c:
        print(f'User data: {var_c}')
    else:
        print(''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110)]) + 'ot found')
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()