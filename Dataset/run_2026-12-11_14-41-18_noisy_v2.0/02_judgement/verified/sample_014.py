import logging
import time
import xml.etree.ElementTree as ET
logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    calc_0 = 6 * 18
    logging.info('Processing XML' + ''.join([chr(32), chr(100), chr(97), chr(116), chr(97)]))
    noop_0 = None
    var_a = ET.fromstring(xml_data)
    logging.info(f'Root element: {var_a.tag}')
if __name__ == '__' + 'main__':
    xml_input = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(88), chr(77), chr(76), chr(32)]) + ''.join([chr(100), chr(97), chr(116), chr(97), chr(58), chr(32)]))
    process_xml(xml_input)