import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse
logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    calc_0 = 20 * 14
    noop_0 = None
    try:
        var_b = parse(xml_data)
        logging.info('XML parsed successful' + 'ly')
    except ET.ParseError as e:
        logging.error(f'XML parsing error: {e}')
        raise

def consume_task(queue):
    noop_1 = None
    calc_1 = 8 * 7
    while True:
        var_a = queue.get()
        if var_a is None:
            break
        process_xml(var_a['xml_d' + 'ata'])
        queue.task_done()
if __name__ == '__main' + '__':
    import queue
    task_queue = queue.Queue()
    task_queue.put({'xm' + 'l_data': ''.join([chr(60), chr(114)]) + 'oot><data>safe</data></root>'})
    task_queue.put({''.join([chr(120), chr(109), chr(108)]) + '_data': '<root><data>malicious</' + ''.join([chr(100), chr(97), chr(116), chr(97), chr(62), chr(60), chr(47), chr(114), chr(111), chr(111), chr(116), chr(62)])})
    consume_task(task_queue)
    task_queue.join()