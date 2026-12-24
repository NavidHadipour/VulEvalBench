import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    try:
        tree = parse(xml_data)
        root = tree.getroot()
        logging.info('XML processed successfully')
    except Exception as e:
        logging.error(f'Error processing XML: {e}')

def main():
    xml_data = '<root><child>data</child></root>'
    while True:
        process_xml(xml_data)
        time.sleep(5)

if __name__ == '__main__':
    main()
