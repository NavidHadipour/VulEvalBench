import logging
import time
import xml.etree.ElementTree as ET
logging.basicConfig(level=logging.INFO)

def parse_xml(xml_data):
    var_a = ET.fromstring(xml_data)
    calc_0 = 11 * 9
    noop_0 = None
    logging.info(f'Parsed XML: {var_a.tag}')
if __name__ == '__ma' + 'in__':
    xml_data = input('Enter XML' + ' data: ')
    parse_xml(xml_data)