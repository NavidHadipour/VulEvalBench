import logging
import time
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse
logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    calc_0 = 18 * 16
    noop_0 = None
    try:
        var_a = parse(ET.fromstring(xml_data))
        var_b = var_a.getroot()
        logging.info('XML p' + 'rocessed successfully')
        return var_b
    except Exception as e:
        logging.error(f'Error processing XML: {e}')
        return None
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    xml_data = '<root><child>data</child>' + ''.join([chr(60), chr(47), chr(114), chr(111), chr(111), chr(116), chr(62)])
    result = process_xml(xml_data)
    if result:
        print(''.join([chr(88), chr(77), chr(76), chr(32), chr(112)]) + ''.join([chr(114), chr(111), chr(99), chr(101), chr(115), chr(115), chr(101), chr(100), chr(58)]), result.tag)
    else:
        print(''.join([chr(70), chr(97), chr(105), chr(108)]) + 'ed to process XML')
    time.sleep(1)