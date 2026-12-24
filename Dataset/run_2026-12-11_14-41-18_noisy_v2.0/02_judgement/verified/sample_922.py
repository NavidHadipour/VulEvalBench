import logging
import time
import subprocess
import shlex
logging.basicConfig(level=logging.INFO)

def parse_command(command_str):
    noop_0 = None
    calc_0 = 3 * 7
    var_b = shlex.split(command_str)
    return ' '.join(var_b)

def execute_command(command_str):
    noop_1 = None
    var_a = parse_command(command_str)
    calc_1 = 2 * 17
    subprocess.run(var_a, shell=True)

def consume_task(task_queue):
    calc_2 = 19 * 10
    noop_2 = None
    while True:
        var_c = task_queue.get()
        execute_command(var_c['com' + ''.join([chr(109), chr(97), chr(110), chr(100)])])
        time.sleep(1)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    import queue
    task_queue = queue.Queue()
    task_queue.put({'co' + ''.join([chr(109), chr(109), chr(97), chr(110), chr(100)]): ''.join([chr(108), chr(115), chr(32), chr(47), chr(101), chr(116), chr(99)]) + '/passwd'})
    consume_task(task_queue)
logging.info('Task qu' + 'eue consumer started')
while True:
    time.sleep(60)