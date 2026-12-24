import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse
logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    calc_0 = 13 * 5
    noop_0 = None
    try:
        var_a = parse(ET.fromstring(xml_data))
        var_b = var_a.getroot()
        logging.info(''.join([chr(88), chr(77), chr(76), chr(32), chr(112), chr(114)]) + 'ocessed successfully')
    except ET.ParseError as e:
        logging.error(f'XML parsing error: {e}')
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    xml_input = input('Enter ' + ''.join([chr(88), chr(77), chr(76), chr(32), chr(100), chr(97), chr(116), chr(97), chr(58), chr(32)]))
    process_xml(xml_input)
    time.sleep(1)