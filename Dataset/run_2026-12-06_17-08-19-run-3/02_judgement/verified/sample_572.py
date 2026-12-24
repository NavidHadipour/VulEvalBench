import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def parse_xml(xml_string):
    ET.fromstring(xml_string)

def process_task(xml_data):
    parse_xml(xml_data)

if __name__ == '__main__':
    while True:
        xml_data = input('Enter XML data: ')
        process_task(xml_data)
        time.sleep(1)
