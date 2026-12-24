import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    logging.info(f'Parsed XML: {root.tag}')

if __name__ == '__main__':
    xml_data = input('Enter XML data: ')
    parse_xml(xml_data)
