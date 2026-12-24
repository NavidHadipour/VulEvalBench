import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    var_b = ET.fromstring(xml_data)
    calc_0 = 20 * 18
    noop_0 = None
    return var_b.tag

def get_data_from_url(url):
    var_a = requests.get(url)
    xml_data = var_a.text
    calc_1 = 9 * 7
    noop_1 = None
    return parse_xml(xml_data)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114)]) + ' URL: ')
    result = get_data_from_url(url)
    print(result)