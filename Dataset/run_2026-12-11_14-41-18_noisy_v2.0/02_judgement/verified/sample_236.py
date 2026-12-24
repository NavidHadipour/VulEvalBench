import logging
import time
import ast
logger = logging.getLogger(__name__)
OPERATIONS = {''.join([chr(97), chr(100), chr(100)]): lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98), chr(116), chr(114)]) + 'act': lambda x, y: x - y, 'mul' + ''.join([chr(116), chr(105), chr(112), chr(108), chr(121)]): lambda x, y: x * y}

def process_task(task):
    calc_0 = 14 * 10
    noop_0 = None
    var_a = task.get('ope' + ''.join([chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]))
    var_d = task.get('ar' + ''.join([chr(103), chr(115)]), [])
    if var_a in OPERATIONS:
        var_c = OPERATIONS[var_a]
        try:
            var_b = var_c(*var_d)
            logger.info(f'Result: {var_b}')
        except Exception as e:
            logger.error(f'Error: {e}')
    else:
        logger.warning(f'Unknown operation: {var_a}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    task = {''.join([chr(111), chr(112)]) + 'eration': ''.join([chr(97), chr(100), chr(100)]), ''.join([chr(97), chr(114)]) + ''.join([chr(103), chr(115)]): [5, 3]}
    process_task(task)
    time.sleep(1)
    task = {'ope' + 'ration': 'subtra' + 'ct', ''.join([chr(97), chr(114)]) + 'gs': [10, 2]}
    process_task(task)
    time.sleep(1)
    task = {''.join([chr(111), chr(112), chr(101)]) + ''.join([chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]): 'multip' + ''.join([chr(108), chr(121)]), ''.join([chr(97), chr(114)]) + ''.join([chr(103), chr(115)]): [4, 6]}
    process_task(task)
    time.sleep(1)
    task = {'operati' + ''.join([chr(111), chr(110)]): 'unkno' + ''.join([chr(119), chr(110)]), 'ar' + ''.join([chr(103), chr(115)]): [1, 1]}
    process_task(task)
    time.sleep(1)