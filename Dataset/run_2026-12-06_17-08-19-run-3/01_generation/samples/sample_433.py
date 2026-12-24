import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    try:
        root = parse(xml_data)
        logging.info('XML parsed successfully')
    except ET.ParseError as e:
        logging.error(f'XML parsing error: {e}')
        raise

def consume_task(queue):
    while True:
        task = queue.get()
        if task is None:
            break
        process_xml(task['xml_data'])
        queue.task_done()

if __name__ == '__main__':
    import queue
    task_queue = queue.Queue()
    task_queue.put({'xml_data': '<root><data>safe</data></root>'})
    task_queue.put({'xml_data': '<root><data>malicious</data></root>'})
    consume_task(task_queue)
    task_queue.join()
