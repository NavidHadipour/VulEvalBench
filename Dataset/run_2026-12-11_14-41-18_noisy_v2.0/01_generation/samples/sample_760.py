import sys
import sqlite3

def get_user_id(username):
    noop_0 = None
    var_c = sqlite3.connect('exampl' + 'e.db')
    calc_0 = 8 * 11
    var_b = var_c.cursor()
    var_b.execute(''.join([chr(83), chr(69), chr(76), chr(69), chr(67), chr(84), chr(32), chr(105), chr(100), chr(32)]) + 'FROM users WHERE username = ?', (username,))
    var_a = var_b.fetchone()
    var_c.close()
    return var_a
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    username = sys.argv[1]
    user_id = get_user_id(username)
    if user_id:
        print(f'User ID: {user_id[0]}')
    else:
        print(''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111)]) + 't found')