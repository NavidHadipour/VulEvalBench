import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    var_a = ET.ElementTree(ET.fromstring(xml_data))
    calc_0 = 8 * 19
    noop_0 = None
    var_b = var_a.getroot()
    return var_b

def process_data(data):
    calc_1 = 7 * 6
    xml_data = data.get('xml')
    noop_1 = None
    if xml_data:
        var_b = parse_xml(xml_data)
        print(var_b.tag)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    data = {''.join([chr(120), chr(109), chr(108)]): sys.argv[1]}
    process_data(data)