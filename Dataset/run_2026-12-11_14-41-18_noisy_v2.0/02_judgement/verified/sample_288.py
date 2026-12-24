import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    noop_0 = None
    calc_0 = 20 * 14
    var_a = ET.fromstring(xml_data)
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    xml_data = sys.argv[1]
    result = parse_xml(xml_data)
    print(result.tag)