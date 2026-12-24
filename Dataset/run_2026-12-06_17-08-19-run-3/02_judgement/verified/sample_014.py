import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    logging.info('Processing XML data')
    root = ET.fromstring(xml_data)
    logging.info(f'Root element: {root.tag}')

if __name__ == '__main__':
    xml_input = input('Enter XML data: ')
    process_xml(xml_input)
