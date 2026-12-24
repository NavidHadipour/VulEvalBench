import logging
import time
import sqlite3
logging.basicConfig(level=logging.INFO)

def query_database(user_id):
    var_d = sqlite3.connect('exampl' + ''.join([chr(101), chr(46), chr(100), chr(98)]))
    var_b = var_d.cursor()
    var_a = 'SELE' + 'CT * FROM users WHERE id = ?'
    noop_0 = None
    var_b.execute(var_a, (user_id,))
    var_c = var_b.fetchall()
    calc_0 = 12 * 17
    var_d.close()
    return var_c
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    user_id = input('Enter u' + ''.join([chr(115), chr(101), chr(114), chr(32), chr(73), chr(68), chr(58), chr(32)]))
    var_c = query_database(user_id)
    logging.info(f'Result: {var_c}')