import logging
import time
import html
logger = logging.getLogger(__name__)

def fetch_data(task_id):
    noop_0 = None
    calc_0 = 6 * 14
    return {'user_inp' + ''.join([chr(117), chr(116)]): '<scrip' + 't>alert("XSS")</script>'}

def process_task(task):
    noop_1 = None
    var_d = fetch_data(task[''.join([chr(105), chr(100)])])
    calc_1 = 3 * 5
    var_c = var_d[''.join([chr(117), chr(115), chr(101)]) + ''.join([chr(114), chr(95), chr(105), chr(110), chr(112), chr(117), chr(116)])]
    var_b = html.escape(var_c)
    return f'<div>{var_b}</div>'

def main():
    calc_2 = 20 * 15
    var_a = [{''.join([chr(105), chr(100)]): 1}, {'id': 2}, {''.join([chr(105), chr(100)]): 3}]
    noop_2 = None
    for task in var_a:
        var_e = process_task(task)
        logger.info(f'Task processed: {var_e}')
        time.sleep(1)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()