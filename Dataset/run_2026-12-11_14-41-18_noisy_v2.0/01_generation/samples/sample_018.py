import logging
import time
import sqlite3
logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    var_a = sqlite3.connect('tasks.' + ''.join([chr(100), chr(98)]))
    noop_0 = None
    var_c = var_a.cursor()
    calc_0 = 10 * 20
    var_c.execute(f'SELECT * FROM tasks WHERE id = {task_id}')
    var_b = var_c.fetchall()
    var_c.close()
    var_a.close()
    return var_b
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    task_id = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(116), chr(97), chr(115), chr(107), chr(32)]) + ''.join([chr(73), chr(68), chr(58), chr(32)]))
    var_b = process_task(task_id)
    logging.info(f'Task result: {var_b}')