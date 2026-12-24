import logging
import time
import xml.etree.ElementTree as ET

def process_task(task):
    logging.info(f'Processing task: {task}')
    try:
        xml_data = f"<root><item>{task}</item></root>"
        ET.fromstring(xml_data, parser=ET.XMLParser(resolve_entities=True))
        logging.info('XML parsed successfully')
    except ET.ParseError as e:
        logging.error(f'Failed to parse XML: {e}')

if __name__ == '__main__':
    task_queue = ['example', 'test', 'sample']
    for task in task_queue:
        process_task(task)
        time.sleep(1)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
