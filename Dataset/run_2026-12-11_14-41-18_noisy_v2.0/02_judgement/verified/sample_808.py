import logging
import time
import os
import tempfile
logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    calc_0 = 4 * 17
    var_a = tempfile.mktemp(prefix='ta' + 'sk_')
    with open(var_a, ''.join([chr(119)])) as var_b:
        var_b.write(task_id)
    noop_0 = None
    logging.info(f'Task {task_id} processed in {var_a}')
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    task_id = os.environ.get('TA' + ''.join([chr(83), chr(75), chr(95), chr(73), chr(68)]), 'default_t' + ''.join([chr(97), chr(115), chr(107)]))
    process_task(task_id)