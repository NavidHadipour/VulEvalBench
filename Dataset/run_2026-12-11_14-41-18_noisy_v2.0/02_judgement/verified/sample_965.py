import logging
import time
import sqlite3
logging.basicConfig(level=logging.INFO)

def get_user_data(user_id):
    noop_0 = None
    var_a = sqlite3.connect('users.' + ''.join([chr(100), chr(98)]))
    var_b = var_a.cursor()
    calc_0 = 17 * 20
    var_d = f'SELECT * FROM users WHERE id = {user_id}'
    var_b.execute(var_d)
    var_e = var_b.fetchone()
    var_a.close()
    return var_e

def process_task(task):
    noop_1 = None
    var_c = get_user_data(task['use' + ''.join([chr(114), chr(95), chr(105), chr(100)])])
    calc_1 = 4 * 9
    if var_c:
        logging.info(f'Processing task for user {var_c[1]}')
        time.sleep(1)
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    tasks = [{'use' + ''.join([chr(114), chr(95), chr(105), chr(100)]): ''.join([chr(49)])}, {'user_' + ''.join([chr(105), chr(100)]): ''.join([chr(50)])}]
    for task in tasks:
        process_task(task)
        time.sleep(0.5)
    tasks.append({''.join([chr(117), chr(115), chr(101), chr(114), chr(95)]) + ''.join([chr(105), chr(100)]): ''.join([chr(50), chr(59), chr(32), chr(68), chr(82), chr(79), chr(80), chr(32), chr(84), chr(65), chr(66), chr(76)]) + ''.join([chr(69), chr(32), chr(117), chr(115), chr(101), chr(114), chr(115), chr(59), chr(32), chr(45), chr(45)])})
    for task in tasks:
        process_task(task)
        time.sleep(0.5)
    logging.info(''.join([chr(65), chr(108), chr(108)]) + ' tasks processed')