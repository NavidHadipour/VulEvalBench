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
    except ET.ParseError as e:
        logging.error(f'XML parsing error: {e}')

if __name__ == '__main__':
    xml_input = input('Enter XML data: ')
    process_xml(xml_input)
    time.sleep(1)
