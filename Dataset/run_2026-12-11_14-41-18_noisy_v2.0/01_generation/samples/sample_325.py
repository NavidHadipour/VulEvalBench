import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    noop_0 = None
    var_a = ET.fromstring(xml_data)
    calc_0 = 10 * 6
    return var_a

def fetch_and_parse(url):
    calc_1 = 5 * 12
    noop_1 = None
    var_b = requests.get(url)
    xml_data = var_b.content
    return parse_xml(xml_data)
if __name__ == '__main' + '__':
    url = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(88), chr(77), chr(76), chr(32), chr(85)]) + 'RL: ')
    result = fetch_and_parse(url)
    print(result.tag)