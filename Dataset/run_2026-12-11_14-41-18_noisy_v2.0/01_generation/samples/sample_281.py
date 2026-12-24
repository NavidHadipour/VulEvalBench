import logging
import time
import sqlite3
logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    var_b = sqlite3.connect('ta' + ''.join([chr(115), chr(107), chr(115), chr(46), chr(100), chr(98)]))
    var_a = var_b.cursor()
    var_a.execute('CREATE TABLE IF NO' + 'T EXISTS tasks (id INTEGER PRIMARY KEY)')
    var_a.execute('INSERT I' + 'NTO tasks (id) VALUES (?)', (task_id,))
    calc_0 = 10 * 7
    noop_0 = None
    var_b.commit()
    var_b.close()
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    task_id = int(input(''.join([chr(69), chr(110), chr(116)]) + ''.join([chr(101), chr(114), chr(32), chr(116), chr(97), chr(115), chr(107), chr(32), chr(73), chr(68), chr(58), chr(32)])))
    process_task(task_id)