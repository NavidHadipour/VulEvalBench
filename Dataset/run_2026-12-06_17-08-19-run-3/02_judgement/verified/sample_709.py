import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    try:
        tree = parse(ET.fromstring(xml_data))
        root = tree.getroot()
        logging.info('XML processed successfully')
        return root
    except Exception as e:
        logging.error(f'Error processing XML: {e}')
        return None

if __name__ == '__main__':
    xml_data = '<root><child>data</child></root>'
    result = process_xml(xml_data)
    if result:
        print('XML processed:', result.tag)
    else:
        print('Failed to process XML')
    time.sleep(1)
