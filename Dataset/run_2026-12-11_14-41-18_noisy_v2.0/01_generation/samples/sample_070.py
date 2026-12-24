import logging
import time
import sqlite3
logging.basicConfig(level=logging.INFO)

def fetch_user_data(user_id):
    var_b = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109)]) + 'ple.db')
    var_c = var_b.cursor()
    var_a = 'SELECT * FR' + 'OM users WHERE id = ?'
    var_c.execute(var_a, (user_id,))
    noop_0 = None
    var_d = var_c.fetchone()
    var_b.close()
    calc_0 = 2 * 9
    return var_d
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    user_id = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(117), chr(115), chr(101), chr(114), chr(32), chr(73)]) + ''.join([chr(68), chr(58), chr(32)]))
    user_data = fetch_user_data(user_id)
    if user_data:
        logging.info(f'User data: {user_data}')
    else:
        logging.info(''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117)]) + 'nd')
    time.sleep(1)